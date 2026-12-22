# LOT-015 • Full-stack integration

- State: done, merged. Owner: yessetz/lottery-infra. Milestone: M1. Priority: milestone-critical.
- Created UTC: 2026-12-21T02:32:00+00:00. Updated UTC: 2026-12-21T02:38:47+00:00. History: planned → active → awaiting review → merged → done.
- User need and scope: Full-stack integration. Later milestones follow the global roadmap.
- Dependencies: LOT-003 and LOT-010 through LOT-014. All LOT-010 through LOT-014 dependencies merged. Branch: `feat/LOT-015-integration`.
- Implementation paths: compose.yaml, tests/integration, tests/e2e, scripts/check_contracts.py, docs/runbooks/local.md.
- Acceptance and tests: `make test-integration; make test-live; make check-contracts`. Evidence: Compose, contracts, live and fixture integration passed; live 1,448 confirmed, 29 first-run requests, zero second-run requests.
- Security and recovery: scoped changes, no committed credentials or raw datasets. Validate and correct failures on this branch. Revert scoped changes if needed, preserve database volumes.
- Risk: dependent PRs and environment availability. Record actual checks before marking ready.
- Interface and data lineage: see implementation and canonical contracts in the owning repository.
- Review evidence: [PR #4](https://github.com/yessetz/lottery-infra/pull/4). Implementation head `8bc1c7f21664c8c3a5d8a697e11051776e3b066c`. Target `feat/LOT-003-compose`, eventual base `main`. Recorded 2026-12-21T02:38:17+00:00. Implementation merged.


```mermaid
flowchart TD
  N1["Start separate database projects"]
  N2["Sync eligible dates"]
  N1 --> N2
  N3["Prove no-op and gap repair"]
  N2 --> N3
  N4["Restart persistent stack"]
  N3 --> N4
  N5["Verify browser and contracts"]
  N4 --> N5
  N5 -->|Validation fails| N1
```

| Requirement | Step | Diagram/node | Source path | Test ID | Evidence | Status |
|---|---|---|---|---|---|---|
| R1 | Full-stack integration | N1–N5 | compose.yaml, tests/integration, tests/e2e, scripts/check_contracts.py, docs/runbooks/local.md | make test-integration; make test-live; make check-contracts | Compose, contracts, live and fixture integration passed; live 1,448 confirmed, 29 first-run requests, zero second-run requests | done |
| R2 | Source calls and restart persistence | N1,N2,N3,N4 | tests/integration/run.py | make test-integration | Exact two-date fixture repair; restart preserved four revisions | done |
| R3 | Real timeline and dashboard | N2,N5 | tests/integration/live.py | make test-live | 1,448 live draws with no outstanding gaps | done |
| R4 | Private contract and generated client | N5 | scripts/check_contracts.py | make check-contracts | Both schema hashes and generated client matched | done |

Merge confirmation: [PR #4](https://github.com/yessetz/lottery-infra/pull/4) merged at 2026-12-22T02:47:12Z, SHA `a3d4f34d5cc680ce2e594103629380a96fa4fe31`. Live and fixture integration, contract, documentation and GitHub CI passed. Closeout recorded 2026-12-22T02:48:45+00:00. Next: LOT-020 Forecast ledger, when the M2 implementation scope is requested.

[Acceptance evidence and reproduction](evidence/acceptance.md).
