# LOT-040 • Advanced heat maps

- State: actual, awaiting review. Owner: yessetz/lottery-infra. Priority: milestone-critical. Milestone: M4.
- Created UTC: 2026-12-24T23:14:13+00:00. History: planned → active.
- Branch: `feat/LOT-040-advanced-heatmaps` from `main`. Eventual base `main`. Depends on LOT-032 comparisons.
- Scope: Isolated integration, architecture and measured acceptance. No provider changes, new games, live model changes or deployment.

## Outcome

Validate accuracy, browser access, cache identity and recovery with disposable Compose projects. See [architecture and operations](../../../architecture/heatmaps.md).

## Implementation and acceptance

1. Start an isolated fixture or archive copy in `tests/integration/isolated.py`. Verify archive counts unchanged across analysis.
2. Validate all eleven analyses in `tests/integration/heatmaps.py`. Verify 157 dates and all expected counts.
3. Check filters and keyboard inspection in `tests/e2e/heatmaps.spec.ts`. Verify one browser scenario per mode.
4. Repair and correct then restart in `tests/integration/heatmaps.py`. Verify revised third slot and persisted cache.
5. Remove only disposable projects in `tests/integration/isolated.py`. Verify temporary volumes removed.

```mermaid
flowchart TD
  A[Read stored inputs and scope] --> N1[Start an isolated fixture or archive copy]
  N1 --> N2[Validate all eleven analyses]
  N2 --> N3[Check filters and keyboard inspection]
  N3 --> N4[Repair and correct then restart]
  N4 --> N5[Remove only disposable projects]
  N5 --> Z[Save evidence for review]
  N2 -->|Invalid or unavailable| F[Show failure and preserve prior state]
  F -->|Recheck snapshot or restore service| A
```

## Verification

`make check-contracts`, `make test-heatmaps` and `make test-heatmaps-2024` passed. On an isolated copy of 157 confirmed 2024 drawings, all eleven view and pool configurations matched their expected totals. Positions contained 785 observations, pairs contained 1,570 unordered white and 785 mixed occurrences, and completed gaps totaled 716 white and 131 red. No drawing provider requests occurred. The first browser pass timed out on a select locator. Selecting the combobox by accessible role resolved it. The complete rerun passed.

[Per-view evidence and timings](evidence/maps-2024.json). The eleven requests took 0.645–1.653 seconds including polling and row pagination. Repeating Positions took 0.028 seconds with no new job. In the synthetic project, December 14 and 19 were the only repair dates. A subsequent audited correction changed the position snapshot and removed one occurrence of 31 at rank three. The new result survived a restart.

## Data, risks and recovery

Each view uses the original scheduled dates, current confirmed revisions, effective pool sizes and missing dates. A versioned parameter and revision hash identifies each calculation. Existing jobs and heatmap_results support this without a migration. Sparse samples and multiple comparisons can exaggerate apparent trends. Treat these as descriptions of history. Corrections select a new cache identity. Preserve previous entries. The API remains the only persistent writer. Worker access uses private authenticated leases. After three failed attempts inspect the job error, repair the worker and version a changed calculation before retrying. For a rollback, drain current jobs and restore compatible images and the original Frequency view.

## Review and history

Step 4 of 8. Review LOT-040 API → Analysis → Web → Infra and then LOT-041 in the same order. Updated 2026-12-24T23:25:46+00:00. Awaiting cross-repository review and CI. Keep this record in actual until implementation merges. Record the merge time and SHA in milestone closeout.

| Requirement | Step | Diagram/node | Source path | Test ID | Evidence | Status |
|---|---|---|---|---|---|---|
| R1 | Start an isolated fixture or archive copy | N1 | tests/integration/isolated.py | make test-heatmaps-2024 | archive counts unchanged across analysis | local pass |
| R2 | Validate all eleven analyses | N2 | tests/integration/heatmaps.py | make test-heatmaps-2024 | 157 dates and all expected counts | local pass |
| R3 | Check filters and keyboard inspection | N3 | tests/e2e/heatmaps.spec.ts | make test-heatmaps | one browser scenario per mode | local pass |
| R4 | Repair and correct then restart | N4 | tests/integration/heatmaps.py | make test-heatmaps | revised third slot and persisted cache | local pass |
| R5 | Remove only disposable projects | N5 | tests/integration/isolated.py | make test-heatmaps | temporary volumes removed | local pass |

Implementation commit `ab65b49761186c9fefb8a6d4098ca748f3da19ab`. Review [Api #17](https://github.com/yessetz/lottery-api/pull/17) → [Analysis #13](https://github.com/yessetz/lottery-analysis/pull/13) → [Web #11](https://github.com/yessetz/lottery-web/pull/11) → [Infra #11](https://github.com/yessetz/lottery-infra/pull/11). [CI and review status](https://github.com/yessetz/lottery-infra/pull/11/checks).
