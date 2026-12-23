# LOT-032 • M3 historical replay integration and comparison acceptance

- State: actual, awaiting review. Owner: yessetz/lottery-infra. Milestone: M3. Priority: milestone-critical.
- Created and updated UTC: 2026-12-23T21:03:19+00:00. History: planned → active → awaiting review.
- Branch: `feat/LOT-032-comparisons`. Dependencies: API LOT-030 #13 and Analysis #9, API LOT-031 #14 and Analysis #10, API LOT-032 #15, Analysis #11, Web #9.
- Scope: M3 historical replay integration and comparison acceptance. M4 advanced heat maps and M5 deployment are subsequent milestones.

## Scope and acceptance

Extend the existing Compose fixture configuration with an optional synthetic history start, preserving the default short fixture. The new integration runner starts a unique project and has separate synthetic and real-archive paths. It verifies browser preview and creation, chronological resume across a restart, paired evaluation persistence, exact prior-revision and prediction reproduction, comparison report equality, idempotent request retries and unchanged source-attempt counts. The real path streams the existing live history into a private temporary backup, restores it in an isolated project and runs two full 2024 experiments with actual stored drawing revisions. The browser checks the comparison graph, per-model detail, keyboard selection and mobile layout. The original live volume is never used by either replay test.

```mermaid
flowchart TD
  N1[Start unique fixture or restore private archive copy] --> N2[Apply migrations and validate contracts]
  N2 --> N3[Preview and create replay]
  N3 --> N4[Generate and score paired targets]
  N4 --> N5[Persist report and prediction hash]
  N5 --> N6[Repeat same input and seed]
  N6 --> N7[Verify reproducibility and unchanged source counters]
  N7 --> N8[Inspect browser comparison and target]
  N8 --> N9[Remove isolated test project]
  N2 --> N10[Back up live volume and upgrade]
  N10 --> N11[Verify existing history and read-only live browser]
  N4 -->|Failure| N12[Collect logs and recover scoped tests]
  N12 --> N1
```

[Replay architecture, prediction lifecycle and first user journey](../../../architecture/replay.md) · [Local runbook and recovery](../../../runbooks/local.md) · [Measured acceptance and review sequence](evidence/acceptance.md).

## Tests and risks

Run all component check targets, `make check-contracts`, `make test-integration`, `make test-replay`, `make test-replay-2024` and `make test-live`. Local and real-archive acceptance passed. The 2024 validation covered 157 paired dates, 628 forecasts and 628 evaluations per run, reproduced predictions and reports across two runs, and reported zero replay provider calls. The 2025 final evaluation remains reserved.

The populated live database was backed up and upgraded from 006 to 008. All 1,449 real drawing revisions, result events and existing histories survived, the scheduler resumed healthy, and the initial sync made zero requests. Each test runner tears down only its own uniquely named project. Real-archive and synthetic experiments run independently from the provider. Restore from the verified private backup if migration recovery requires it. Review the actual measured negative skill and availability limitations in the evidence.

| Requirement | Step | Diagram/node | Source path | Test ID | Evidence | Status |
|---|---|---|---|---|---|---|
| R1 | Isolated cold start and matching contracts | N1,N2 | compose.yaml, scripts/check_contracts.py, tests/integration/replay.py | make check-contracts, make test-replay | Passed | actual |
| R2 | Durable paired runs, equal budgets and reproducibility | N3,N4,N5,N6,N7 | tests/integration/replay.py | make test-replay, make test-replay-2024 | 5 fixture and 157 real paired dates, 2 runs each, zero replay calls | actual |
| R3 | Browser creation, comparison and target inspection | N3,N8 | tests/e2e/experiments.spec.ts | make test-replay, make test-replay-2024 | Two browser tests passed, screenshots and mobile checks | actual |
| R4 | Live migration and existing forecast/sync regression | N10,N11 | tests/integration/live.py, tests/integration/run.py | make test-integration, make test-live | Six regression and live browser tests passed, 1,449 revisions preserved | actual |
| R5 | Isolated recovery and cleanup | N9,N12 | tests/integration/replay.py | make test-replay, make test-replay-2024 | Repeat after restart, both projects removed | actual |

Next review action is to merge implementation PRs in the documented dependency order. Record exact merges after review in a grouped M3 documentation closeout.

Review [PR #9](https://github.com/yessetz/lottery-infra/pull/9). Implementation commit `80a5d30f000012ad5bae687d051d59b458c7ffc4`. Base `main`, eventual `main`.
