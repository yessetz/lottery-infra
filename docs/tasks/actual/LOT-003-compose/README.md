# LOT-003 • Local Compose orchestration

- State: actual, awaiting dependency review. Owner: yessetz/lottery-infra. Milestone: M0. Priority: milestone-critical.
- Created UTC: 2026-12-21T02:17:00+00:00. Updated UTC: 2026-12-21T02:38:47+00:00. History: planned → active → awaiting review.
- User need and scope: Local Compose orchestration. Later milestones follow the global roadmap.
- Dependencies: LOT-002. Merge after dependencies. Branch: `feat/LOT-003-compose`.
- Implementation paths: compose.yaml, Makefile, docs/runbooks/local.md.
- Acceptance and tests: `make config-check; make start`. Evidence: make config-check and make start passed; web HTTP 200, database/API/worker/web healthy.
- Security and recovery: scoped changes, no committed credentials or raw datasets. Validate and correct failures on this branch. Revert scoped changes if needed, preserve database volumes.
- Risk: dependent PRs and environment availability. Record actual checks before marking ready.
- Interface and data lineage: see implementation and canonical contracts in the owning repository.
- Review evidence: [https://github.com/yessetz/lottery-infra/pull/3](https://github.com/yessetz/lottery-infra/pull/3). Implementation head at review snapshot `6cc958683cb1ba2193bb4a1a8681ea5772aa6a93`. Target `feat/LOT-002-scaffold-ci`, eventual base `main`. Recorded 2026-12-21T02:35:20+00:00. Awaiting review and merge.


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
| R1 | Local Compose orchestration | N1–N4 | compose.yaml, Makefile, docs/runbooks/local.md | make config-check; make start | make config-check and make start passed; web HTTP 200, database/API/worker/web healthy | actual |

Next: review changes and complete dependent tasks. Closeout requires merged SHA and date.
