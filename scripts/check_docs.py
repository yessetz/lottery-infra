"""Validate durable task state, local links, and traceability."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
seen = {}
for directory in (root / 'docs/tasks').iterdir():
    if not directory.is_dir():
        continue
    assert directory.name in {'actual', 'blocked', 'canceled', 'done'}, directory
    for record in directory.glob('LOT-*/README.md'):
        task = record.parent.name.split('-', 2)[:2]
        key = '-'.join(task)
        assert key not in seen, f'Duplicate task: {key}'
        seen[key] = record
        body = record.read_text()
        assert f'State: {directory.name}' in body, record
        assert '| Requirement | Step | Diagram/node | Source path | Test ID | Evidence | Status |' in body, record
        assert '```mermaid' in body or 'diagrams/' in body, record
for path in (root / 'docs').rglob('*.md'):
    for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
        if '://' in target or target.startswith('#'):
            continue
        target = target.split('#')[0]
        if target:
            assert (path.parent / target).exists(), f'{path}: {target}'
assert (root / 'AGENTS.md').exists()
print(f'Validated {len(seen)} unique task records and local documentation links')
