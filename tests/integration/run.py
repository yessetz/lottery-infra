"""Disposable, deterministic, fixture-only full-stack integration."""
import json
import os
from pathlib import Path
import secrets
import socket
import subprocess
import tempfile
import urllib.request

root=Path(__file__).resolve().parents[2]
project=f'lottery-integration-{secrets.token_hex(5)}'


def run_browser(url, mode, screenshot=None):
    env=os.environ|{'LOTTERY_WEB_URL':url,'LOTTERY_TEST_MODE':mode}
    if screenshot:
        env['LOTTERY_SCREENSHOT']=str(screenshot)
    subprocess.run(['npm','exec','--','playwright','test'],cwd=root/'tests/e2e',env=env,check=True)


def run_fixture():
    with socket.socket() as sock:
        sock.bind(('127.0.0.1',0))
        port=sock.getsockname()[1]
    url=f'http://localhost:{port}'
    with tempfile.TemporaryDirectory(prefix='lottery-integration-') as temp:
        env_file=Path(temp)/'fixture.env'
        env_file.write_text(f'POSTGRES_PASSWORD={secrets.token_hex(24)}\nWORKER_TOKEN={secrets.token_hex(32)}\nDATA_MODE=fixture\nWEB_PORT={port}\n')
        env_file.chmod(0o600)
        base=['docker','compose','-p',project,'--env-file',str(env_file)]
        initial='2026-12-17T12:00:00Z'
        later='2026-12-20T12:00:00Z'
        def compose(*args,now=initial,scenario='gap',capture=False):
            env=os.environ|{'FIXTURE_NOW':now,'FIXTURE_SCENARIO':scenario,'DATA_MODE':'fixture','WEB_PORT':str(port)}
            return subprocess.run([*base,*args],env=env,cwd=root,check=True,text=True,stdout=subprocess.PIPE if capture else None).stdout
        def sync(now=initial,scenario='gap'):
            output=compose('run','--build','--rm','--no-deps','sync',now=now,scenario=scenario,capture=True)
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
            repaired=sync(later,'initial')
            assert (repaired['requested'],repaired['inserted'],repaired['source_calls'],repaired['outstanding'])==(2,2,1,0)
            dates=sql('SELECT dates FROM source_attempts ORDER BY id DESC LIMIT 1')
            assert dates=='{2026-12-14,2026-12-19}',dates
            noop=sync(later,'initial')
            assert (noop['inserted'],noop['source_calls'],noop['confirmed'])==(0,0,4)
            counts=sql('SELECT (SELECT count(*) FROM expected_draws),(SELECT count(*) FROM draw_revisions),(SELECT count(*) FROM result_events)')
            assert counts=='4|4|4',counts
            print(f'Exact repair dates: {dates}; draw/revision/event counts: {counts}',flush=True)
            compose('stop','web','analysis','api','db')
            compose('up','-d','--wait','db','api','analysis','web')
            assert sql('SELECT count(*) FROM draw_revisions')=='4'
            print('Restart preserved all four revisions',flush=True)
            with urllib.request.urlopen(url+'/api/v1/games/powerball/sync-status') as response:
                status=json.load(response)
            assert status['data_mode']=='fixture' and status['confirmed']==4 and status['outstanding']==0
            run_browser(url,'fixture',os.getenv('LOTTERY_SCREENSHOT'))
        finally:
            # Only this newly generated project and its own named volumes are removed.
            compose('down','--volumes','--remove-orphans')


if __name__=='__main__':
    run_fixture()
