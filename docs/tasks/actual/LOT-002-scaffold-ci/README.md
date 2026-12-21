# LOT-002 • Scaffolds and CI

- State: actual, awaiting dependency review. Owner: yessetz/lottery-infra. Milestone: M0. Priority: milestone-critical.
- Created UTC: 2026-12-21T02:15:46+00:00. Updated UTC: 2026-12-21T02:38:47+00:00. History: planned → active → awaiting review.
- User need and scope: Scaffolds and CI. Later milestones follow the global roadmap.
- Dependencies: LOT-001. Merge after dependencies. Branch: `feat/LOT-002-scaffold-ci`.
- Implementation paths: Dockerfile or Makefile, .github/workflows, tools/docs.
- Acceptance and tests: `make check`. Evidence: Local make docs-check and make check passed.
- Security and recovery: scoped changes, no committed credentials or raw datasets. Validate and correct failures on this branch. Revert scoped changes if needed, preserve database volumes.
- Risk: dependent PRs and environment availability. Record actual checks before marking ready.
- Interface and data lineage: see implementation and canonical contracts in the owning repository.
- Review evidence: [https://github.com/yessetz/lottery-infra/pull/2](https://github.com/yessetz/lottery-infra/pull/2). Implementation head at review snapshot `6dbb404e7b411f8294f7950c8b1212a549f72619`. Target `docs/LOT-001-governance`, eventual base `main`. Recorded 2026-12-21T02:35:20+00:00. Awaiting review and merge.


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
| R1 | Scaffolds and CI | N1–N4 | Dockerfile or Makefile, .github/workflows, tools/docs | make check | Local make docs-check and make check passed | actual |

Next: review changes and complete dependent tasks. Closeout requires merged SHA and date.
