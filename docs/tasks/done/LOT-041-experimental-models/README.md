# LOT-041 • Experimental replay models

- State: done, merged. Owner: yessetz/lottery-infra. Priority: milestone-critical. Milestone: M4.
- Created UTC: 2026-12-24T23:26:22+00:00. History: planned → active → awaiting review → done. Updated UTC: 2026-12-26T16:18:40Z.
- Branch: `feat/LOT-041-experimental-models` from `feat/LOT-040-advanced-heatmaps`. Retargeted to `main` after [LOT-040](../LOT-040-advanced-heatmaps/README.md) merged. Builds on LOT-032 comparisons.
- Scope: Isolated integration, architecture and measured acceptance. No provider changes, new games, live model changes or deployment.

## Outcome

Measure six registered historical models at identical target dates and ticket budgets. Freeze [the evaluation protocol](../../../research/lot-041-protocol.json) after deterministic 2024 verification. Retain private ledgers and publish aggregates. See the [workflow and diagrams](../../../architecture/replay.md) and [recovery instructions](../../../runbooks/local.md).

## Implementation and acceptance

1. Run synthetic selection and paired replay in `tests/e2e/experimental-models.spec.ts`. Verify four defaults, two opt-ins, 120 evaluations.
2. Validate all six models on the archive in `tests/integration/experimental_models.py`. Verify two reproducible 942-forecast runs.
3. Preserve four baseline measurements in `tests/integration/replay.py`. Verify M3 metrics and input hash reproduced.
4. Commit parameters and exact source revisions in `docs/research/lot-041-protocol.json`. Verify clean API and analysis commits from 2024.
5. Evaluate 2025 once using the frozen protocol in `tests/integration/experimental_models.py`. Verify 942 evaluations and no source calls.
6. Preserve ledger backups outside version control in `tests/integration/isolated.py`. Verify private archive copy and aggregate reports.

```mermaid
flowchart TD
  A[Read stored inputs and scope] --> N1[Run synthetic selection and paired replay]
  N1 --> N2[Validate all six models on the archive]
  N2 --> N3[Preserve four baseline measurements]
  N3 --> N4[Commit parameters and exact source revisions]
  N4 --> N5[Evaluate 2025 once using the frozen protocol]
  N5 --> N6[Preserve ledger backups outside version control]
  N5 -->|Interrupted| R[Inspect preserved original run]
  R -->|Recover original ledger| N6
  N6 --> Z[Save evidence for review]
  N2 -->|Invalid or unavailable| F[Show failure and preserve prior state]
  F -->|Recheck snapshot or restore service| A
```

## Verification

`make check-contracts` matched both schemas and the generated web client. `make test-integration`, `make test-replay` and `make test-replay-2024` passed the original three browser regressions and both original replay checks. `make test-experimental-models` and `make test-experimental-2024` passed two further browser scenarios. Six models on 157 dates gave 942 forecasts per run and 1,884 ticket evaluations in total. Both 2024 reports and full prediction digests matched, including the original four models’ aggregate performance. No provider requests during replay.

[Fixture evidence](evidence/synthetic.json) · [2024 results](evidence/2024-validation.json)

[Measured results and restore checks](evidence/acceptance.md) · [2025 final evaluation](evidence/2025-final.json)

The single 2025 evaluation completed with 942 tickets and zero provider calls after protocol commit `7e506de`. Neither experimental method showed a clear advantage over uniform. Both saved ledgers restored with matching prediction digests. The local upgrade and all four live browser checks passed.

## M4 closeout checks

On 2026-12-26, `make check-contracts` verified the API schemas and generated client against the merged files. The three `make test-live` browser checks and the live `heatmaps.spec.ts` scenario passed. The local archive had 1,450 confirmed draws and 1,450 revisions through 2026-12-23. No dates were outstanding and the latest sync made zero source calls. The live ledger still contained zero forecasts, evaluations and replays. The checks used the recorded 2025 evidence without repeating the final run.

See the [M4 merge history](../../roadmap.md#verified-m4-implementation-merges) for all eight merge commits and timestamps.

## Data, risks and recovery

Pinned revisions, model configuration, seeds, input dates, checksums, Git SHA and code hashes stay in the existing immutable ledger. The API is the sole persistent writer. No migration is needed. Late corrections and missing publication times limit retrospective claims. The UI labels date-only reconstructions. A failed job requires recovery with the same model source and a recorded reason. Keep every prior run and restore compatible images before retrying. Disable new experimental submissions before rollback and retain a compatible reader for six-model reports.

## Merge and verification

Step 8 of 8. [PR #12](https://github.com/yessetz/lottery-infra/pull/12) merged into `main` at 2026-12-26T16:14:06Z in [`f23b7630901c0cfcba1b94e9c55c37198628c6d8`](https://github.com/yessetz/lottery-infra/commit/f23b7630901c0cfcba1b94e9c55c37198628c6d8). The merged files match the reviewed branch.

The [branch build](https://github.com/yessetz/lottery-infra/actions/runs/51688027180), [pull request checks](https://github.com/yessetz/lottery-infra/actions/runs/51688033951) and [main build](https://github.com/yessetz/lottery-infra/actions/runs/51973656216) passed.

| Requirement | Step | Diagram/node | Source path | Test ID | Evidence | Status |
|---|---|---|---|---|---|---|
| R1 | Run synthetic selection and paired replay | N1 | tests/e2e/experimental-models.spec.ts | make test-experimental-models | four defaults, two opt-ins, 120 evaluations | done |
| R2 | Validate all six models on the archive | N2 | tests/integration/experimental_models.py | make test-experimental-2024 | two reproducible 942-forecast runs | done |
| R3 | Preserve four baseline measurements | N3 | tests/integration/replay.py | make test-replay-2024 | M3 metrics and input hash reproduced | done |
| R4 | Commit parameters and exact source revisions | N4 | docs/research/lot-041-protocol.json | verify_freeze | clean API and analysis commits from 2024 | done |
| R5 | Evaluate 2025 once using the frozen protocol | N5 | tests/integration/experimental_models.py | make evaluate-2025 | 942 evaluated tickets and zero provider calls | done |
| R6 | Preserve ledger backups outside version control | N6 | tests/integration/isolated.py | pg_restore and digest | both dumps restored with matching prediction hashes | done |

Implementation commit `7e506dec2ddf0ae5ae24452325b93a3678e56c26`. Review snapshot `8df655085afdd2b8b8a73366f14b83223fc810dd`. Merge order [API #18](https://github.com/yessetz/lottery-api/pull/18) → [Analysis #14](https://github.com/yessetz/lottery-analysis/pull/14) → [Web #12](https://github.com/yessetz/lottery-web/pull/12) → [Infra #12](https://github.com/yessetz/lottery-infra/pull/12). [CI and review status](https://github.com/yessetz/lottery-infra/pull/12/checks).
