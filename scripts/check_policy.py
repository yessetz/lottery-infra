"""Verify master policy locally and against existing sibling clones."""
from pathlib import Path

root=Path(__file__).resolve().parents[1]
master=(root/'docs/governance/policy.md').read_text().strip()
for repo in ('infra','api','analysis','web'):
    path=root.parent/f'lottery-{repo}'/'AGENTS.md'
    if not path.exists():
        if repo=='infra':
            raise AssertionError('Infra policy missing')
        print(f'Skipped unavailable sibling: {repo}')
        continue
    common=path.read_text().split('<!-- COMMON POLICY START -->',1)[1].split('<!-- COMMON POLICY END -->',1)[0].strip()
    assert common==master,f'Common policy drift: {repo}'
    print(f'{repo}: common policy matches')
