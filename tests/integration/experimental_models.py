"""Paired M4 validation with a separate, source-locked final evaluation."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
from uuid import uuid4

from isolated import isolated
from replay import MODELS, submit, validate_run, wait_complete
from run import BASE, root, read_json, run_browser

NAMES = MODELS + ["exponential-decay-v1", "regularized-gap-v1"]
ARCHIVES = Path.home() / ".local" / "share" / "lottery-lab" / "LOT-041"
PROTOCOL = root / "docs" / "research" / "lot-041-protocol.json"


def configuration(year, fixture):
    return {
        "from": f"{year}-01-01",
        "to": f"{year}-01-10" if fixture else f"{year}-12-31",
        "session": "main",
        "models": NAMES,
        "seed": "42",
        "tickets_per_draw": 2 if fixture else 1,
    }


def git(directory, *args):
    return subprocess.check_output(
        ["git", "-C", str(directory), *args], text=True
    ).strip()


def verify_freeze(config):
    if not PROTOCOL.is_file():
        raise RuntimeError(
            "The final protocol must be committed before evaluating 2025"
        )
    if (
        git(root, "status", "--porcelain")
        or git(root, "show", "HEAD:" + str(PROTOCOL.relative_to(root)))
        != PROTOCOL.read_text().strip()
    ):
        raise RuntimeError("Use the committed evaluation runner and protocol")
    protocol = json.loads(PROTOCOL.read_text())
    if protocol["configuration"] != config:
        raise RuntimeError("Frozen configuration differs")
    for repo, key in [("api", "server_git_sha"), ("analysis", "analysis_sha")]:
        checkout = root.parent / f"lottery-{repo}"
        if git(checkout, "rev-parse", "HEAD") != protocol[key] or git(
            checkout, "status", "--porcelain"
        ):
            raise RuntimeError(f"Final evaluation requires the frozen {repo} revision")
    if (
        hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        != protocol["runner_sha256"]
    ):
        raise RuntimeError("Evaluation runner differs from the frozen protocol")
    return protocol


def digest(project, ident, n):
    records = project.sql(f"""SELECT t.target_date,m.model_name,f.seed,f.training_snapshot_hash,f.input_date_from,f.input_date_to,
        v.git_sha,v.code_hash,f.configuration,f.white_probabilities,f.red_probabilities,ft.ordinal,ft.whites,ft.red,
        e.result_revision_id,e.white_hits,e.red_hit
        FROM replay_steps s JOIN replay_targets t ON t.id=s.target_id JOIN replay_models m ON m.id=s.model_id
        JOIN forecasts f ON f.id=s.forecast_id JOIN model_versions v ON v.id=f.model_version_id
        JOIN forecast_tickets ft ON ft.forecast_id=f.id JOIN evaluations e ON e.ticket_id=ft.id
        WHERE s.run_id={int(ident)} ORDER BY t.target_date,m.model_name,ft.ordinal""")
    assert len(records.splitlines()) == n
    return hashlib.sha256(records.encode()).hexdigest()


def validate_predictions(project, config, ident, dates, real):
    run, report = wait_complete(project.url, ident)
    validate_run(run, report, dates, config["tickets_per_draw"], NAMES)
    assert run["history_basis"] == "date_only"
    assert report["bootstrap_replicates"] == 1000 and report["block_size"] == min(
        10, dates
    )
    assert report["rolling_window"] == 30 and report["confidence_level"] == 0.95
    assert all(
        m["version"]["git_sha"] == report["producer_git_sha"] for m in run["models"]
    )
    if real:
        assert not report["source_dirty"] and all(
            not m["version"]["source_dirty"] for m in run["models"]
        )
    assert run["models"][-1]["parameters"] == dict(gap_cap=30, uniform_percent=90)
    assert run["models"][-2]["parameters"] == dict(half_life=30, weight_scale=10**9)
    return run, report, digest(project, ident, run["planned_tickets"])


def measure(project, config, protocol):
    dates = 157 if project.real else 5
    before = project.counts()
    year = config["from"][:4]
    if project.real:
        key = uuid4()
        code, first = submit(project.url, config, key)
        assert code == 202
        ident = first["run_id"]
    else:
        run_browser(project.url, project.mode, spec="experimental-models.spec.ts")
        ident = read_json(project.url, BASE + "/replays")["items"][0]["run_id"]
    first, report, hash1 = validate_predictions(
        project, config, ident, dates, project.real
    )
    ids = [ident]
    if protocol is None:
        key = uuid4()
        code, second = submit(project.url, config, key)
        assert code == 202 and second["run_id"] != ident
        code, same = submit(project.url, config, key)
        assert code == 200 and same["run_id"] == second["run_id"]
        ids.append(second["run_id"])
        repeat, report2, hash2 = validate_predictions(
            project, config, ids[-1], dates, project.real
        )
        assert first["snapshot_hash"] == repeat["snapshot_hash"]
        assert (
            report == report2
            and hash1 == hash2
            and hash1 == digest(project, ident, first["planned_tickets"])
        )
        if project.real:
            run_browser(
                project.url,
                project.mode,
                os.getenv("LOTTERY_EXPERIMENT_SCREENSHOT"),
                "experimental-models.spec.ts",
            )
    assert project.counts() == before
    models = [
        {k: v for k, v in row.items() if k != "series"} for row in report["models"]
    ]
    if year == "2024" and project.real:
        m3 = root / "docs/tasks/done/LOT-032-comparisons/evidence/2024-summary.json"
        assert json.loads(m3.read_text())["models"] == models[:4], (
            "M3 baseline metrics changed"
        )
    if protocol:
        assert (
            protocol["paired_dates"] == dates
            and protocol["analysis_sha"] == report["producer_git_sha"]
        )
        assert protocol["comparison_code_hash"] == report["code_hash"]
        assert protocol["model_specs"] == first["models"]
    return dict(
        configuration=config,
        mode="stored archive copy" if project.real else "synthetic",
        paired_dates=dates,
        runs=len(ids),
        run_ids=ids,
        forecasts_per_run=first["planned_forecasts"],
        tickets_per_run=first["planned_tickets"],
        evaluations=first["planned_tickets"] * len(ids),
        history_basis=first["history_basis"],
        snapshot_hash=first["snapshot_hash"],
        prediction_sha256=hash1,
        report_input_hash=report["input_hash"],
        archive_counts=before,
        source_calls_during_replay=0,
        analysis_sha=report["producer_git_sha"],
        server_git_sha=project.env["LOTTERY_API_GIT_SHA"],
        comparison_code_hash=report["code_hash"],
        source_dirty=report["source_dirty"],
        model_specs=first["models"],
        models=models,
    )


def main(mode):
    real = mode != "fixture"
    final = mode == "final-2025"
    year = 2025 if final else 2024
    config = configuration(year, not real)
    protocol = verify_freeze(config) if final else None
    if real and any(
        git(root.parent / repo, "status", "--porcelain")
        for repo in ("lottery-api", "lottery-analysis")
    ):
        raise RuntimeError(
            "Use clean API and analysis revisions for recorded experiments"
        )
    if real:
        ARCHIVES.mkdir(parents=True, exist_ok=True, mode=0o700)
        # Exclusive directory creation keeps the final evaluation out of repeat test runs.
        folder = ARCHIVES / (
            "final-2025"
            if final
            else "validation-" + datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
        )
        if final and folder.exists():
            raise RuntimeError(
                f"Final evaluation already reserved. Inspect its preserved evidence in {folder}"
            )
        folder.mkdir(mode=0o700)
        print("Private run archive", folder, flush=True)
    with isolated(real, long_fixture=True) as project:
        try:
            data = measure(project, config, protocol)
            summary = json.dumps(data, sort_keys=True, indent=2) + "\n"
            if real:
                (folder / "summary.json").write_text(summary)
            if os.getenv("LOTTERY_MODEL_EVIDENCE"):
                Path(os.environ["LOTTERY_MODEL_EVIDENCE"]).write_text(summary)
            print(
                "Verified",
                mode,
                data["runs"],
                "runs,",
                data["evaluations"],
                "ticket evaluations",
                flush=True,
            )
        finally:
            if real:
                project.backup(folder / "runs.dump")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["fixture", "validation-2024", "final-2025"])
    main(parser.parse_args().mode)
