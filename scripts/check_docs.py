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
        diagrams = re.findall(r"```mermaid\n([\s\S]*?)\n```", body)
        nodes = set(re.findall(r"\b([A-Za-z][A-Za-z0-9_]*)\s*\[", "\n".join(diagrams)))
        requirements = set()
        for line in body.splitlines():
            if not re.match(r"\| R\d+ \|", line):
                continue
            columns = [cell.strip() for cell in line.split('|')[1:-1]]
            assert len(columns) == 7 and all(columns), f'Incomplete trace row: {record}'
            assert columns[0] not in requirements, f'Duplicate requirement: {record}'
            requirements.add(columns[0])
            assert set(re.findall(r"[A-Za-z][A-Za-z0-9_]*", columns[2])) <= nodes, f'Unknown diagram node: {record}'
        assert requirements, f'No traceability requirements: {record}'
for path in (root / 'docs').rglob('*.md'):
    for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
        if '://' in target or target.startswith('#'):
            continue
        target = target.split('#')[0]
        if target:
            assert (path.parent / target).exists(), f'{path}: {target}'
assert (root / 'AGENTS.md').exists()
print(f'Validated {len(seen)} unique task records and local documentation links')
