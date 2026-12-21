# LOT-003 • Local Compose orchestration

- State: done, merged. Owner: yessetz/lottery-infra. Milestone: M0. Priority: milestone-critical.
- Created and updated UTC: 2026-12-21T02:17:00+00:00. History: planned → active → awaiting review → merged → done.
- User need and scope: Local Compose orchestration. Later milestones follow the global roadmap.
- Dependencies: LOT-002. LOT-002 dependencies merged. Branch: `feat/LOT-003-compose`.
- Implementation paths: compose.yaml, Makefile, docs/runbooks/local.md.
- Acceptance and tests: `make config-check; make start`. Evidence: make config-check and make start passed; web HTTP 200, database/API/worker/web healthy.
- Security and recovery: scoped changes, no committed credentials or raw datasets. Validate and correct failures on this branch. Revert scoped changes if needed, preserve database volumes.
- Risk: dependent PRs and environment availability. Record actual checks before marking ready.
- Interface and data lineage: see implementation and canonical contracts in the owning repository.

```mermaid
flowchart TD
  N1["Generate local configuration"]
  N2["Start database and migration"]
  N1 --> N2
  N3["Start API worker and web"]
  N2 --> N3
  N4["Check localhost readiness"]
  N3 --> N4
  N4 -->|Validation fails| N1
```

| Requirement | Step | Diagram/node | Source path | Test ID | Evidence | Status |
|---|---|---|---|---|---|---|
| R1 | Local Compose orchestration | N1–N4 | compose.yaml, Makefile, docs/runbooks/local.md | make config-check; make start | make config-check and make start passed; web HTTP 200, database/API/worker/web healthy | done |

Merge confirmation: [PR #3](https://github.com/yessetz/lottery-infra/pull/3) merged at 2026-12-21T03:02:36Z, SHA `090db56cece73ef80b597a487a1d7b4a13381b4d`. M0 startup, health, configuration and M1 restart persistence evidence passed. GitHub CI passed before merge. Closeout recorded 2026-12-21T03:04:01+00:00. Next: [LOT-010 Rules and schema](https://github.com/yessetz/lottery-api/pull/3).
