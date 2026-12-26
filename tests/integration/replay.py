"""Exercise paired replay twice in a disposable fixture or a private archive copy."""

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import secrets
import socket
import subprocess
import tempfile
import time
import urllib.request
from uuid import uuid4

from run import BASE, build_environment, read_json, root, run_browser

MODELS = ["seeded-uniform-v1", "frequency-30-v1", "frequency-100-v1", "frequency-300-v1"]


def submit(url, config, key):
    request = urllib.request.Request(
        url + BASE + "/replays",
        data=json.dumps(config).encode(),
        headers={"Content-Type": "application/json", "Idempotency-Key": str(key)},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.status, json.load(response)


def wait_complete(url, ident):
    deadline = time.monotonic()+600
    last = -1
    while time.monotonic()<deadline:
        status=read_json(url,BASE+f"/replays/{ident}")
        assert status["status"]!="failed",status["failed_jobs"]
        if status["completed_targets"]!=last and (
            last<0 or status["completed_targets"]%20==0 or status["completed_targets"]==status["eligible_targets"]
        ):
            last=status["completed_targets"]
            print(f"Replay {ident}: {last}/{status['eligible_targets']} paired dates, {status['status']}",flush=True)
        if status["status"]=="completed":
            report=read_json(url,BASE+f"/replays/{ident}/comparison")["report"]
            assert report is not None
            return status,report
        time.sleep(0.7)
    raise AssertionError(f"Replay {ident} exceeded completion deadline")


def validate_run(run, report, dates, budget, models=MODELS):
    assert run["status"]=="completed" and run["eligible_targets"]==dates
    assert run["excluded_targets"]==0 and run["completed_targets"]==dates
    assert run["frozen_forecasts"]==run["scored_forecasts"]==run["planned_forecasts"]==dates*len(models)
    assert run["planned_tickets"]==dates*len(models)*budget
    assert [m["model_name"] for m in report["models"]]==models
    paired=[point["target_date"] for point in report["models"][0]["series"]]
    assert len(set(paired))==dates
    for model in report["models"]:
        assert model["target_count"]==dates and model["ticket_count"]==dates*budget
        assert [p["target_date"] for p in model["series"]]==paired
        assert sum(model["white_hit_distribution"])==dates*budget
        assert 0<=model["red_hit_rate"]<=1
        assert model["white_skill_interval"]["lower"]<=model["white_skill_interval"]["upper"]
        assert model["red_skill_interval"]["lower"]<=model["red_skill_interval"]["upper"]
    uniform=report["models"][0]
    assert math.isclose(uniform["white_brier"],(5/69)*(1-5/69))
    assert math.isclose(uniform["red_brier"],(1/26)*(1-1/26))
    assert abs(uniform["white_skill"])<1e-10 and abs(uniform["red_skill"])<1e-10


def run_replay(real):
    project=f"lottery-replay-{'archive' if real else 'fixture'}-{secrets.token_hex(4)}"
    with socket.socket() as sock:
        sock.bind(("127.0.0.1",0))
        port=sock.getsockname()[1]
    url=f"http://localhost:{port}"
    config=dict(session="main",**{"from":"2024-01-01","to":"2024-12-31" if real else "2024-01-10"},
                models=MODELS,tickets_per_draw=1 if real else 2,seed="42")
    dates=157 if real else 5
    mode="live" if real else "fixture"
    with tempfile.TemporaryDirectory(prefix="lottery-replay-") as temp:
        path=Path(temp)
        env_file=path/"replay.env"
        env_file.write_text(f"POSTGRES_PASSWORD={secrets.token_hex(24)}\nWORKER_TOKEN={secrets.token_hex(32)}\nDATA_MODE={mode}\nWEB_PORT={port}\n")
        env_file.chmod(0o600)
        env=os.environ|build_environment(root)|{
            "DATA_MODE":mode,"WEB_PORT":str(port),"FIXTURE_HISTORY_START":"2021-08-23",
            "FIXTURE_NOW":"2024-01-11T12:00:00Z","FIXTURE_SCENARIO":"initial",
        }
        base=["docker","compose","-p",project,"--env-file",str(env_file)]

        def compose(*args,capture=False):
            return subprocess.run([*base,*args],cwd=root,env=env,check=True,text=True,
                                  stdout=subprocess.PIPE if capture else None).stdout

        def sql(statement):
            return compose("exec","-T","db","psql","-X","-v","ON_ERROR_STOP=1","-U","lottery","-d","lottery","-Atc",statement,capture=True).strip()

        def counts():
            return sql("""SELECT (SELECT count(*) FROM expected_draws),(SELECT count(*) FROM draw_revisions),
              (SELECT count(*) FROM source_attempts),(SELECT count(*) FROM import_runs),(SELECT count(*) FROM result_events)""")

        def run_evidence(ident):
            # Include every frozen ticket, probability vector, snapshot, provenance and scored revision.
            rows=sql(f"""SELECT t.target_date,m.model_name,f.seed,f.training_snapshot_hash,f.input_date_from,f.input_date_to,
              v.git_sha,v.code_hash,f.white_probabilities,f.red_probabilities,ft.ordinal,ft.whites,ft.red,
              e.result_revision_id,e.white_hits,e.red_hit
              FROM replay_steps s JOIN replay_targets t ON t.id=s.target_id JOIN replay_models m ON m.id=s.model_id
              JOIN forecasts f ON f.id=s.forecast_id JOIN model_versions v ON v.id=f.model_version_id
              JOIN forecast_tickets ft ON ft.forecast_id=f.id JOIN evaluations e ON e.ticket_id=ft.id
              WHERE s.run_id={int(ident)} ORDER BY t.target_date,m.model_name,ft.ordinal""")
            assert len(rows.splitlines())==dates*len(MODELS)*config["tickets_per_draw"]
            return hashlib.sha256(rows.encode()).hexdigest()

        try:
            if real:
                compose("up","-d","--wait","db")
                archive=path/"archive.dump"
                with archive.open("wb") as file:
                    archive.chmod(0o600)
                    subprocess.run(["docker","compose","-p","lottery-live","--env-file",str(root/".env.live"),
                                    "exec","-T","db","pg_dump","-Fc","-U","lottery","-d","lottery"],
                                   cwd=root,check=True,stdout=file)
                with archive.open("rb") as file:
                    subprocess.run([*base,"exec","-T","db","pg_restore","--exit-on-error","--no-owner",
                                    "--no-privileges","-U","lottery","-d","lottery"],
                                   cwd=root,env=env,check=True,stdin=file)
                print("Restored existing live archive into isolated replay project",flush=True)
            compose("up","-d","--build","--wait","db","api","analysis","web")
            if not real:
                compose("run","--build","--rm","--no-deps","sync")
            baseline=counts()
            if real:
                status,first=submit(url,config,uuid4())
                assert status==202
                first_id=first["run_id"]
            else:
                run_browser(url,mode,os.getenv("LOTTERY_EXPERIMENT_CREATION_SCREENSHOT"),
                            "experiments.spec.ts","create and inspect a fixture experiment")
                first_id=read_json(url,BASE+"/replays")["items"][0]["run_id"]
            first,first_report=wait_complete(url,first_id)
            validate_run(first,first_report,dates,config["tickets_per_draw"])
            first_hash=run_evidence(first_id)
            assert counts()==baseline,"Replay changed the source archive"
            if not real:
                compose("stop","analysis")
            retry_key=uuid4()
            status,second=submit(url,config,retry_key)
            assert status==202 and second["run_id"]!=first_id
            code,repeat=submit(url,config,retry_key)
            assert code==200 and repeat["run_id"]==second["run_id"]
            if not real:
                assert second["status"]=="queued"
                compose("stop","web","api","db")
                compose("up","-d","--wait","db","api","analysis","web")
            second,second_report=wait_complete(url,second["run_id"])
            validate_run(second,second_report,dates,config["tickets_per_draw"])
            assert first["snapshot_hash"]==second["snapshot_hash"]
            assert first_report==second_report,"Comparison report changed on identical replay"
            assert run_evidence(second["run_id"])==first_hash,"Frozen prediction data changed"
            assert run_evidence(first_id)==first_hash,"Prior replay changed across repeat or restart"
            total=dates*len(MODELS)*config["tickets_per_draw"]*2
            assert sql(f"""SELECT count(*) FROM evaluations e JOIN forecast_tickets ft ON ft.id=e.ticket_id
              JOIN replay_steps s ON s.forecast_id=ft.forecast_id
              WHERE s.run_id IN ({int(first_id)},{int(second['run_id'])})""")==str(total)
            assert counts()==baseline,"Replay requested or modified draw history"
            if real:
                run_browser(url,mode,os.getenv("LOTTERY_EXPERIMENT_COMPARISON_SCREENSHOT"),
                            "experiments.spec.ts","inspect stored comparison from real history")
            summary={
                "mode":"live archive copy" if real else "synthetic fixture",
                "configuration":config,"paired_dates":dates,"runs":2,
                "forecasts_per_run":first["planned_forecasts"],"tickets_per_run":first["planned_tickets"],
                "evaluations":total,"source_calls_during_replay":0,"archive_counts":baseline,
                "history_basis":first["history_basis"],"snapshot_hash":first["snapshot_hash"],
                "prediction_sha256":first_hash,"report_input_hash":first_report["input_hash"],
                "reproduced_predictions_and_reports":True,
                "producer_git_sha":first_report["producer_git_sha"],"comparison_code_hash":first_report["code_hash"],
                "source_dirty":first_report["source_dirty"],
                "models":[{k:v for k,v in model.items() if k!="series"} for model in first_report["models"]],
            }
            if os.getenv("LOTTERY_REPLAY_EVIDENCE"):
                Path(os.environ["LOTTERY_REPLAY_EVIDENCE"]).write_text(json.dumps(summary,indent=2,sort_keys=True)+"\n")
            print("Replay acceptance "+json.dumps(summary,sort_keys=True),flush=True)
        except Exception:
            compose("logs","--tail","80","api","analysis")
            raise
        finally:
            compose("down","--volumes","--remove-orphans")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--real-2024",action="store_true")
    run_replay(parser.parse_args().real_2024)
