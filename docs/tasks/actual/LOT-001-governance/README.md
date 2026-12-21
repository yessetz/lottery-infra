# LOT-001 • Governance and task system

- State: actual, awaiting review. Owner: yessetz/lottery-infra. Priority: foundational. Milestone: M0.
- Created UTC: 2026-12-21T02:13:37+00:00. Updated UTC: 2026-12-21T02:38:47+00:00. History: planned → active → awaiting review.
- Need: independently maintain repository policies and durable task records.
- Scope: governance, task directories, traceability and documentation validation. Deployment and application implementation follow other tasks.
- Dependencies: verified owner, empty remote and authorized initialization.
- Branch: `docs/LOT-001-governance`. PR and checks recorded during review. Merge before LOT-002.
- Risk: policy drift and remote races. Canonical policy: infra `docs/governance/policy.md`.
- Acceptance: policy present, task states unique, links and required fields valid.
- Security: credentials and raw data excluded by policy and ignore rules. Recovery: review scoped diff and correct on task branch.
- Review evidence: [https://github.com/yessetz/lottery-infra/pull/1](https://github.com/yessetz/lottery-infra/pull/1). Implementation head at review snapshot `db6f3b9adef8802775fbf1811e00bcfeea199945`. Target `main`, eventual base `main`. Recorded 2026-12-21T02:35:20+00:00. Awaiting review and merge.


```mermaid
flowchart LR
  A[Verify owner and remote] --> B[Initialize base]
  B --> C[Persist task rules]
  C --> D[Validate records]
  D --> E[Review PR]
  D -->|Failure| C
```

| Requirement | Step | Diagram/node | Source path | Test ID | Evidence | Status |
|---|---|---|---|---|---|---|
| R1 | Persist governance | C | AGENTS.md | docs-check | Local validation | actual |
| R2 | Stable task records | D | docs/tasks/README.md | docs-check | Local validation | actual |

Next: LOT-002 after foundation is available. Closeout requires merge SHA and date.
