# LOT-022 • M2 integration and periodic synchronization

- State: actual, awaiting review. Owner: yessetz/lottery-infra. Milestone: M2. Priority: milestone-critical.
- Created and updated UTC: 2026-12-22T03:43:20+00:00. History: planned → active → awaiting review.
- Need and scope: M2 integration and periodic synchronization. M3 research and M4 position heat maps are later milestones.
- Dependencies: API LOT-022 #11, Analysis LOT-021 #7, Web LOT-021 #7. Branch: `feat/LOT-022-reconciliation`. Merge after dependencies.
- Source paths: compose.yaml, Makefile, scripts/build_provenance.py, tests/integration/run.py, tests/integration/live.py, tests/e2e/forecasts.spec.ts.
- Acceptance and test command: `make check; make check-contracts; make test-integration; make test-live`. Evidence: Three isolated and two live browser checks passed, 1448 live revisions preserved; see acceptance evidence.
- Security and recovery: preserve live and fixture isolation, API-owned database writes, authenticated job leases. Use disposable DB for migration downgrade tests; preserve populated volumes and revert scoped changes if necessary.
- Risk: cutoff transitions, dependency compatibility and interrupted jobs. Record final integration evidence at LOT-022.
- Interface and data lineage: versioned OpenAPI and immutable forecast/result records, as applicable to this scope.

```mermaid
flowchart TD
  N1["Migrate existing volume"]
  N2["Import only eligible gaps"]
  N1 --> N2
  N3["Start interval scheduler"]
  N2 --> N3
  N4["Lock a synthetic manual and seeded forecast"]
  N3 --> N4
  N5["Dispatch result events and score"]
  N4 --> N5
  N6["Append correction evaluation"]
  N5 --> N6
  N7["Restart and verify persistence"]
  N6 --> N7
  N8["Verify live separately"]
  N7 --> N8
  N8 -->|Validation fails| N1
```

| Requirement | Step | Diagram/node | Source path | Test ID | Evidence | Status |
|---|---|---|---|---|---|---|
| R1 | M2 integration and periodic synchronization | N1–N8 | compose.yaml, Makefile, scripts/build_provenance.py, tests/integration/run.py, tests/integration/live.py, tests/e2e/forecasts.spec.ts | make check; make check-contracts; make test-integration; make test-live | Three isolated and two live browser checks passed, 1448 live revisions preserved; see acceptance evidence | actual |

Next: review and complete dependent tasks. Closeout requires merged SHA and date.

## Acceptance detail

[Measured acceptance evidence](evidence/acceptance.md) · [Architecture and lifecycle](../../../architecture/forecasts.md) · [Local operational runbook](../../../runbooks/local.md)

| Requirement | Step | Diagram/node | Source path | Test ID | Evidence | Status |
|---|---|---|---|---|---|---|
| R2 | Lock forecasts before results | N4 | tests/e2e/forecasts.spec.ts | lock manual and generated forecasts | Pending scores are null for three tickets | passed |
| R3 | Import exactly missing dates and no-op repeat | N2, N5 | tests/integration/run.py | exact gap repair | Two dates only, then zero source calls | passed |
| R4 | Automatic scoring and audited correction | N5, N6 | tests/integration/run.py | display scored and corrected forecasts | 66.67% and 83.33% retained | passed |
| R5 | Restart and preserve state | N7 | tests/integration/run.py | restart persistence | Five revisions, two forecasts, six evaluations | passed |
| R6 | Live upgrade and read-only browser | N8 | tests/integration/live.py | forecast-live.spec.ts | 1448 revisions, 1448 dispatched events, zero outstanding | passed |

Review: [PR #7](https://github.com/yessetz/lottery-infra/pull/7), implementation commit `59e503fab31e8b4f955c08e551906790394415cd`. Base `main`, eventual `main`.
