# LOT-002 • Scaffolds and CI

- State: done, merged. Owner: yessetz/lottery-infra. Milestone: M0. Priority: milestone-critical.
- Created and updated UTC: 2026-12-21T02:15:46+00:00. History: planned → active → awaiting review → merged → done.
- User need and scope: Scaffolds and CI. Later milestones follow the global roadmap.
- Dependencies: LOT-001. LOT-001 dependency merged. Branch: `feat/LOT-002-scaffold-ci`.
- Implementation paths: Dockerfile or Makefile, .github/workflows, tools/docs.
- Acceptance and tests: `make check`. Evidence: Local make docs-check and make check passed.
- Security and recovery: scoped changes, no committed credentials or raw datasets. Validate and correct failures on this branch. Revert scoped changes if needed, preserve database volumes.
- Risk: dependent PRs and environment availability. Record actual checks before marking ready.
- Interface and data lineage: see implementation and canonical contracts in the owning repository.

```mermaid
flowchart TD
  N1["Build locked dependencies"]
  N2["Run source checks"]
  N1 --> N2
  N3["Run tests"]
  N2 --> N3
  N4["Validate diagrams"]
  N3 --> N4
  N4 -->|Validation fails| N1
```

| Requirement | Step | Diagram/node | Source path | Test ID | Evidence | Status |
|---|---|---|---|---|---|---|
| R1 | Scaffolds and CI | N1–N4 | Dockerfile or Makefile, .github/workflows, tools/docs | make check | Local make docs-check and make check passed | done |

Merge confirmation: [PR #2](https://github.com/yessetz/lottery-infra/pull/2) merged at 2026-12-21T02:52:48Z, SHA `5563fa9a68dc72ece711014f7b78f4a455155c3c`. Local make docs-check and make check passed. GitHub CI passed before merge. Closeout recorded 2026-12-21T02:55:06+00:00. Next: [LOT-003 Compose](https://github.com/yessetz/lottery-infra/pull/3).
