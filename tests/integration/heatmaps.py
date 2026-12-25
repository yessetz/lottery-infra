"""Exercise all view and pool combinations against a private archive or gap fixture."""

import argparse
import json
import math
import os
from pathlib import Path
import time
from urllib.parse import urlencode
from urllib.request import urlopen

from isolated import isolated
from run import BASE, run_browser


def wait_map(project, view, pool="white", period=None):
    params = {"pool": pool, "limit": 12}
    if project.real:
        params.update({"from": "2024-01-01", "to": "2024-12-31"})
    if period:
        params["period"] = period
    start = time.monotonic()
    rows = []
    while time.monotonic() - start < 60:
        with urlopen(
            project.url + BASE + "/heatmaps/" + view + "?" + urlencode(params),
            timeout=15,
        ) as response:
            payload = json.load(response)
            if response.status == 202:
                time.sleep(0.25)
                continue
        assert (
            payload["view"] == view
            and payload["pool"] == pool
            and payload["data_mode"] == project.mode
        )
        if not rows:
            snapshot = payload["snapshot_hash"]
        assert payload["snapshot_hash"] == snapshot
        rows.extend(payload["rows"])
        if not payload["next_cursor"]:
            assert len(rows) == payload["total_rows"]
            return payload | {"rows": rows}, round(time.monotonic() - start, 3)
        params["cursor"] = payload["next_cursor"]
    raise TimeoutError(view)


def measure(project):
    n = 157 if project.real else 4
    before = project.counts()
    summaries = {}
    for view, pools in [
        ("positions", ["white"]),
        ("temporal", ["white", "red"]),
        ("pairs", ["white", "white_red"]),
        ("recurrence", ["white", "red"]),
        ("deviation", ["white", "red"]),
    ]:
        for pool in pools:
            for period in ["month", "year"] if view == "temporal" else [None]:
                data, elapsed = wait_map(project, view, pool, period)
                assert data["sample_size"] == n and not data["missing_dates"]
                rows = data["rows"]
                cells = [c for r in rows for c in r["cells"]]
                hits = sum(c["count"] for c in cells)
                if view == "positions":
                    assert len(rows) == 5 and len(cells) == 345
                    for row in rows:
                        assert sum(c["count"] for c in row["cells"]) == n
                        assert math.isclose(
                            sum(c["fair_probability"] for c in row["cells"]), 1
                        )
                    assert sum(not c["eligible"] for c in cells) == 20
                if view == "pairs" and pool == "white":
                    assert len(rows) == 69 and hits == 20 * n
                    for i, row in enumerate(rows):
                        for j, c in enumerate(row["cells"]):
                            assert c["count"] == rows[j]["cells"][i]["count"] and c[
                                "eligible"
                            ] == (i != j)
                    hits //= 2
                elif view == "recurrence":
                    assert hits == sum(g["completed"] for g in data["gaps"])
                    assert len(rows) == 7 and all(
                        c["count"] <= c["opportunities"] for c in cells
                    )
                else:
                    assert hits == n * (1 if pool == "red" else 5)
                if view == "temporal":
                    assert len(rows) == (
                        12 if period == "month" and project.real else 1
                    )
                    assert sum(r["cells"][0]["opportunities"] for r in rows) == n
                if view == "deviation":
                    assert math.isclose(sum(c["expected_count"] for c in cells), hits)
                summaries[data["algorithm_version"]] = dict(
                    sample=n,
                    rows=len(rows),
                    hits=hits,
                    seconds_including_polling=elapsed,
                    snapshot=data["snapshot_hash"],
                )
    assert project.counts() == before
    return summaries


def check(real):
    with isolated(real) as project:
        if not real:
            initial, _ = wait_map(project, "recurrence", "red")
            assert (
                initial["missing_dates"] == ["2026-12-14"]
                and initial["gaps"][8]["completed"] == 0
            )
            project.fixture_sync(
                FIXTURE_NOW="2026-12-20T12:00:00Z", FIXTURE_SCENARIO="corrected"
            )
            assert (
                project.sql(
                    "SELECT dates FROM source_attempts ORDER BY id DESC LIMIT 1"
                )
                == "{2026-12-14,2026-12-19}"
            )
            repaired, _ = wait_map(project, "recurrence", "red")
            assert (
                repaired["snapshot_hash"] != initial["snapshot_hash"]
                and repaired["gaps"][8]["completed"] == 3
            )
        summaries = measure(project)
        before = project.counts()
        count = lambda: project.sql(
            "SELECT count(*) FROM jobs WHERE type='advanced_heatmap'"
        )
        jobs = count()
        first, _ = wait_map(project, "positions")
        repeated, t = wait_map(project, "positions")
        assert first == repeated and count() == jobs
        run_browser(
            project.url,
            project.mode,
            os.getenv("LOTTERY_MAP_SCREENSHOT"),
            "heatmaps.spec.ts",
        )
        assert before == project.counts()
        if not real:
            opts = dict(FIXTURE_NOW="2026-12-20T12:00:00Z", FIXTURE_SCENARIO="initial")
            project.fixture_sync(
                "python",
                "-m",
                "app.cli",
                "correct",
                "--date",
                "2026-12-19",
                "--reason",
                "Map correction",
                **opts,
            )
            updated, _ = wait_map(project, "positions")
            assert first["snapshot_hash"] != updated["snapshot_hash"]
            assert (
                first["rows"][2]["cells"][30]["count"]
                == updated["rows"][2]["cells"][30]["count"] + 1
            )
            project.compose("stop", "web", "analysis", "api", "db")
            project.compose("up", "-d", "--wait", "db", "api", "analysis", "web")
            assert updated == wait_map(project, "positions")[0]
        evidence = dict(
            maps=summaries,
            mode=project.mode,
            cache_seconds=t,
            source_calls_during_analysis=0,
            archive_counts=before,
        )
        print("Verified advanced maps", json.dumps(evidence), flush=True)
        if os.getenv("LOTTERY_MAP_EVIDENCE"):
            Path(os.environ["LOTTERY_MAP_EVIDENCE"]).write_text(
                json.dumps(evidence, indent=2, sort_keys=True) + "\n"
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--real-2024", action="store_true")
    check(parser.parse_args().real_2024)
