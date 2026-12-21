"""Create a per-project local configuration without printing credentials."""
import os
from pathlib import Path
import secrets
import sys

mode = sys.argv[1]
assert mode in {'live', 'fixture', 'integration'}
path = Path(f'.env.{mode}')
if not path.exists():
    port = {'live': 8080, 'fixture': 8081, 'integration': 8082}[mode]
    descriptor = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(descriptor, 'w') as stream:
        stream.write(f'POSTGRES_PASSWORD={secrets.token_hex(24)}\nWORKER_TOKEN={secrets.token_hex(32)}\n')
        stream.write(f'DATA_MODE={"live" if mode == "live" else "fixture"}\nWEB_PORT={port}\n')
