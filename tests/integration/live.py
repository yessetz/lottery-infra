"""Live acceptance from the running persistent stack; no provider calls."""
import json
import os
import urllib.request
from run import run_browser

url=os.getenv('LOTTERY_WEB_URL','http://localhost:8080')
with urllib.request.urlopen(url+'/api/v1/games/powerball/sync-status') as response:
    status=json.load(response)
assert status['data_mode']=='live' and status['source']=='ny_open_data'
assert status['confirmed']>0 and status['outstanding']==0 and not status['stale'],status
print(json.dumps({name:status[name] for name in ('confirmed','expected_due','outstanding','latest_confirmed_date','last_run')},sort_keys=True))
run_browser(url,'live',os.getenv('LOTTERY_SCREENSHOT'))

run_browser(url,'live',spec='forecast-live.spec.ts')

run_browser(url,'live',spec='experiment-live.spec.ts')
