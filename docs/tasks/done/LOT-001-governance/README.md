# LOT-001 • Governance and task system

- State: done, merged. Owner: yessetz/lottery-infra. Priority: foundational. Milestone: M0.
- Created and updated UTC: 2026-12-21T02:13:37+00:00. History: planned → active → awaiting review → merged → done.
- Need: independently maintain repository policies and durable task records.
- Scope: governance, task directories, traceability and documentation validation. Deployment and application implementation follow other tasks.
- Dependencies: verified owner, empty remote and authorized initialization.
- Branch: `docs/LOT-001-governance`. Governance PR merged. LOT-002 is now based on `main`.
- Risk: policy drift and remote races. Canonical policy: infra `docs/governance/policy.md`.
- Acceptance: policy present, task states unique, links and required fields valid.
- Security: credentials and raw data excluded by policy and ignore rules. Recovery: review scoped diff and correct on task branch.

```mermaid
flowchart LR
  A[Verify owner and remote] --> B[Initialize base]
  B --> C[Persist task rules]
  C --> D[Validate records]
  D --> E[Review PR]
  E --> F[Merge verified]
  D -->|Failure| C
```

| Requirement | Step | Diagram/node | Source path | Test ID | Evidence | Status |
|---|---|---|---|---|---|---|
| R1 | Persist governance | C | AGENTS.md | docs-check | `make docs-check` passed before review | done |
| R2 | Stable task records | D | docs/tasks/README.md | docs-check | `make docs-check` passed before review | done |

Merge confirmation: [PR #1](https://github.com/yessetz/lottery-infra/pull/1) merged at 2026-12-21T02:44:11Z, SHA `ccfac2e435732cd1057e5b8c2d96380f29d78abc`. Acceptance and local `make docs-check` passed. Closeout recorded 2026-12-21T02:47:24+00:00. Next dependency: [LOT-002 PR #2](https://github.com/yessetz/lottery-infra/pull/2), retargeted to `main`.
