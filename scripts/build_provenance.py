"""Pass exact sibling checkout provenance into container builds."""
from pathlib import Path
import os
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]


def build_environment(root=ROOT):
    values={}
    for repo in ('api','analysis'):
        checkout=root.parent/f'lottery-{repo}'
        sha=subprocess.check_output(['git','-C',str(checkout),'rev-parse','HEAD'],text=True).strip()
        dirty=bool(subprocess.check_output(['git','-C',str(checkout),'status','--porcelain'],text=True).strip())
        values[f'LOTTERY_{repo.upper()}_GIT_SHA']=sha
        values[f'LOTTERY_{repo.upper()}_SOURCE_DIRTY']=str(dirty).lower()
    return values


if __name__=='__main__':
    mode=sys.argv[1]
    assert mode in ('live','fixture')
    env=os.environ|build_environment()|{'DATA_MODE':mode,'WEB_PORT':'8080' if mode=='live' else '8081'}
    raise SystemExit(subprocess.run(sys.argv[2:],env=env).returncode)
