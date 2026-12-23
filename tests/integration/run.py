"""Disposable deterministic full-stack history and forecast integration."""
import json
import math
import os
from pathlib import Path
import secrets
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request

root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root))
from scripts.build_provenance import build_environment  # noqa: E402

project=f'lottery-integration-{secrets.token_hex(5)}'
BASE='/api/v1/games/powerball'


def run_browser(url, mode, screenshot=None, spec='dashboard.spec.ts', grep=None):
    env=os.environ|{'LOTTERY_WEB_URL':url,'LOTTERY_TEST_MODE':mode}
    if screenshot:
        env['LOTTERY_SCREENSHOT']=str(screenshot)
    else:
        env.pop('LOTTERY_SCREENSHOT',None)
    command=['npm','exec','--','playwright','test',spec]
    if grep:command.extend(['--grep',grep])
    subprocess.run(command,cwd=root/'tests/e2e',env=env,check=True)


def read_json(url,path):
    with urllib.request.urlopen(url+path,timeout=10) as response:return json.load(response)


def wait_for_forecasts(url, revision):
    deadline=time.monotonic()+45
    while time.monotonic()<deadline:
        data=read_json(url,BASE+'/forecasts')['items']
        if len(data)==2 and all(f['forecast_status']=='evaluated' and f['current_result_revision']==revision for f in data):
            return {f['label']:f for f in data}
        time.sleep(0.5)
    raise AssertionError(f'Forecast scores for revision {revision} did not complete')


def run_fixture():
    with socket.socket() as sock:
        sock.bind(('127.0.0.1',0))
        port=sock.getsockname()[1]
    url=f'http://localhost:{port}'
    provenance=build_environment(root)
    with tempfile.TemporaryDirectory(prefix='lottery-integration-') as temp:
        env_file=Path(temp)/'fixture.env'
        env_file.write_text(f'POSTGRES_PASSWORD={secrets.token_hex(24)}\nWORKER_TOKEN={secrets.token_hex(32)}\nDATA_MODE=fixture\nWEB_PORT={port}\n')
        env_file.chmod(0o600)
        base=['docker','compose','-p',project,'--env-file',str(env_file)]
        initial='2026-12-17T12:00:00Z'
        later='2026-12-20T12:00:00Z'
        def compose(*args,now=initial,scenario='gap',capture=False):
            env=os.environ|provenance|{'FIXTURE_NOW':now,'FIXTURE_SCENARIO':scenario,'DATA_MODE':'fixture','WEB_PORT':str(port)}
            return subprocess.run([*base,*args],env=env,cwd=root,check=True,text=True,stdout=subprocess.PIPE if capture else None).stdout
        def sync(now=initial,scenario='gap',correction=False):
            command=['python','-m','app.cli','correct','--date','2026-12-19','--reason','Fixture revision'] if correction else []
            output=compose('run','--build','--rm','--no-deps','sync',*command,now=now,scenario=scenario,capture=True)
            result=json.loads(next(line for line in reversed(output.splitlines()) if line.startswith('{')))
            print(json.dumps(result,sort_keys=True),flush=True)
            return result
        def sql(statement):
            return compose('exec','-T','db','psql','-U','lottery','-d','lottery','-Atc',statement,capture=True).strip()
        try:
            compose('up','-d','--build','--wait','db','api','analysis','web')
            first=sync()
            assert (first['confirmed'],first['outstanding'],first['source_calls'])==(2,1,1)
            deferred=sync()
            assert (deferred['source_calls'],deferred['deferred'])==(0,1)
            run_browser(url,'fixture',os.getenv('LOTTERY_FORECAST_CREATION_SCREENSHOT'),'forecasts.spec.ts','lock manual and generated')
            pending=read_json(url,BASE+'/forecasts')['items']
            assert len(pending)==2 and sum(f['ticket_count'] for f in pending)==3
            assert all(f['forecast_status']=='pending' and f['mean_match_percentage'] is None and all(t['evaluation'] is None for t in f['tickets']) for f in pending)
            original={f['id']:[(t['white_numbers'],t['red_number']) for t in f['tickets']] for f in pending}
            print('Two locked forecasts, three tickets and all pending scores null',flush=True)
            repaired=sync(later,'corrected')
            assert (repaired['requested'],repaired['inserted'],repaired['source_calls'],repaired['outstanding'])==(2,2,1,0)
            dates=sql('SELECT dates FROM source_attempts ORDER BY id DESC LIMIT 1')
            assert dates=='{2026-12-14,2026-12-19}',dates
            scored=wait_for_forecasts(url,1)
            manual=scored['Fixture prediction'];e=manual['tickets'][0]['evaluation']
            assert e['white_hits']==3 and e['red_hit'] and math.isclose(e['match_percentage'],100*4/6)
            assert sql('SELECT count(*) FROM evaluations')=='3'
            print('Initial manual score: 3/5 white; red hit; 66.67%; three ticket evaluations',flush=True)
            noop=sync(later,'initial')
            assert (noop['inserted'],noop['source_calls'],noop['confirmed'])==(0,0,4)
            counts=sql('SELECT (SELECT count(*) FROM expected_draws),(SELECT count(*) FROM draw_revisions),(SELECT count(*) FROM result_events),(SELECT count(*) FROM evaluations)')
            assert counts=='4|4|4|3',counts
            print(f'Exact repair dates: {dates}; draw/revision/event/evaluation counts: {counts}',flush=True)
            corrected=sync(later,'initial',correction=True)
            assert (corrected['requested'],corrected['inserted'],corrected['source_calls'])==(1,1,1)
            current=wait_for_forecasts(url,2)
            manual=current['Fixture prediction'];e=manual['tickets'][0]['evaluation']
            assert e['white_hits']==4 and e['red_hit'] and math.isclose(e['match_percentage'],100*5/6)
            assert all(len(t['evaluation_history'])==2 for f in current.values() for t in f['tickets'])
            assert all(original[f['id']]==[(t['white_numbers'],t['red_number']) for t in f['tickets']] for f in current.values())
            assert sql('SELECT count(*) FROM evaluations')=='6'
            print('Correction: 4/5 white; red hit; 83.33%; both evaluations preserved',flush=True)
            compose('stop','web','analysis','api','db')
            compose('up','-d','--wait','db','api','analysis','web')
            assert sql('SELECT count(*) FROM draw_revisions')=='5'
            assert sql('SELECT count(*) FROM forecasts')=='2'
            assert sql('SELECT count(*) FROM evaluations')=='6'
            print('Restart preserved five revisions, two forecasts and six evaluations',flush=True)
            with urllib.request.urlopen(url+BASE+'/sync-status') as response:status=json.load(response)
            assert status['data_mode']=='fixture' and status['confirmed']==4 and status['outstanding']==0
            run_browser(url,'fixture',os.getenv('LOTTERY_SCREENSHOT'))
            run_browser(url,'fixture',os.getenv('LOTTERY_FORECAST_SCORE_SCREENSHOT'),'forecasts.spec.ts','display scored and corrected')
        finally:
            compose('down','--volumes','--remove-orphans')


if __name__=='__main__':
    run_fixture()
