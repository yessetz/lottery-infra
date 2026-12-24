# M3 acceptance evidence

Verified 2026-12-23 UTC. The synthetic acceptance and the archived real-data comparisons used separate unique Compose projects. The live project was upgraded only after taking a private database backup.

## Tests and contracts

| Repository | Command | Observed result |
|---|---|---|
| API | make check | 37 PostgreSQL tests passed, 90% application coverage, Ruff passed, clean upgrade/downgrade/re-upgrade and populated M2 upgrade passed. Seven dependency deprecation warnings. |
| Analysis | make check | 35 tests passed, including all baseline windows, exact sampling marginals, chronology, Brier and paired uncertainty. Ruff passed. |
| Web | make check | Nine component tests passed. TypeScript and Vite build passed. |
| Infra | make check-contracts | API and worker schema snapshots and generated TypeScript client match. |
| Infra | make test-integration | Three existing M1/M2 browser tests passed including exact gap repair, zero-request run, correction scoring, immutable earlier evaluation and restart. |
| Infra | make test-replay | One new synthetic browser test and two independently recorded replays passed. |
| Infra | make test-replay-2024 | One real-history browser test and two full-year replays passed. |
| Infra | make test-live | Three read-only live browser tests passed covering dashboard, forecasts and experiment preview. |

No requested local checks were skipped. CI results for individual implementation PRs are linked in their task records and review pages.

Public contract SHA-256 `5e6069bde5881e1781316eb8d119c7a951362d57d455c241b1321e05ad59339f`.
Worker contract SHA-256 `3df814860d9acefda7bde9d032dd9fc88c3f1a7722a295e04adf26402ac25f36`.

Tested API code at `1c905f020982886f91241e2136fe4f38d6faf354`, worker at `0afa46eadedc3fedb124c96af36e564a37d97f9b` (clean source), web at `5d978b6`. Subsequent model-card and screenshot documentation commits produce final Analysis `2c8756a3c25dc9c9ac92d0365b685b9be40dc0ab` and Web `ccc32db8519018d074e2607fa6f49b03cb459bdc` without modifying tested application code.

## Synthetic replay

The long-history synthetic project contained 374 confirmed drawings and 374 revisions. Initial fixture synchronization used eight synthetic source batches. Both identical replays covered 5 paired targets (January 1–10, 2024), four models, two tickets per model per drawing and seed 42. Each run persisted 20 forecasts and 40 ticket scores. Eighty total evaluations were stored.

The second run was queued with the worker stopped. Retrying its request with the same idempotency key returned the original run. Restarting the project preserved the first run and resumed the second. The predictions, frozen revisions, model configuration, ticket scores and aggregate reports duplicated exactly. Archive row and source-attempt counts before and after both runs matched `374|374|8|1|374` (expected draws, revisions, source attempts, import runs and result events). The prediction digest was `d627d6671430cd670610954106325ab22ed14c849d4fb94158c3a05177645841`. Browser creation, all four target models, eight ticket scores, keyboard access, pool/window controls and responsive overflow checks passed. The isolated volume was removed after the test.

## Real 2024 replay

The runner restored the real live database into a uniquely named separate project. The persistent drawing archive contained 1,449 revisions and 1,450 expected draws (including the next scheduled draw). No provider service ran in the archive-copy project.

| Measurement | Actual |
|---|---:|
| Historical target dates | 157 |
| Excluded target dates | 0 |
| Model configurations | 4 |
| Tickets per model per date | 1 |
| Seed | 42 |
| Forecasts and ticket evaluations per run | 628 |
| Completed independent runs | 2 |
| Total replay evaluations | 1,256 |
| Replay provider calls | 0 |
| Source attempts, import runs and revisions changed by replay | 0 |
| Prediction and report reproducibility | Exact match |

The first target was 2024-01-01. Its prior eligible history contained 369 same-rule draws. The selected 30-, 100- and 300-draw windows began on 2023-10-23, 2023-05-13 and 2022-01-31 respectively and ended on 2023-12-30. The last target was 2024-12-30. Dataset availability is date-only reconstruction. All selected models used the same target set and budget.

### Observed baseline comparison

| Model | White Brier ↓ | Red Brier ↓ | White skill ↑ | Red skill ↑ | Mean ticket overlap | Red hit rate |
|---|---:|---:|---:|---:|---:|---:|
| seeded-uniform-v1 | 0.067213 | 0.036982 | +0.00% | +0.00% | 5.31% | 3.18% |
| frequency-30-v1 | 0.067328 | 0.037014 | -0.17% | -0.09% | 6.05% | 2.55% |
| frequency-100-v1 | 0.067425 | 0.037019 | -0.32% | -0.10% | 7.32% | 3.18% |
| frequency-300-v1 | 0.067285 | 0.037090 | -0.11% | -0.29% | 6.37% | 3.18% |

All three frequency baselines had higher per-pool Brier values than uniform during 2024. Their observed ticket overlaps and probability scores are reported separately. The white skill intervals for the 30- and 100-draw models were below zero; the 300-draw white interval and all three red intervals included zero. The report includes 1,000 paired moving-block resamples with a ten-date block size. The 2025 evaluation period remains reserved.

[Full precision aggregate results](2024-summary.json).

- Run snapshot hash `99a747d6d0dd7b5f5d6480cab86a086db8affe0fe7d6e6428d7d11c343ae31f8`.
- Prediction and evaluation SHA-256 `9c93d6dd3d99ce4a845cc86bb032740320880c7b71a0406fb3eb447452deaaea`.
- Report input hash `36433435edd0c9acd561e7df1228c97b11bc38a7d10c97dc200e6a61ca5003b5`.
- Comparison source hash `f09f22729e09af4b599fee249dd169558ae08059e9e80df1d174d9f852ed699e`.

Both runs produced identical hashes and reports. Browser verification opened the saved real comparison, inspected all four first-target predictions and checked the chart rendering and mobile layout. The isolated archive dump and volume were removed after verification.

### Screenshots

- [Synthetic experiment preview](https://github.com/yessetz/lottery-web/blob/ccc32db8519018d074e2607fa6f49b03cb459bdc/docs/tasks/actual/LOT-032-comparisons/evidence/experiment-creation.png)
- [Real-history 2024 comparison](https://github.com/yessetz/lottery-web/blob/ccc32db8519018d074e2607fa6f49b03cb459bdc/docs/tasks/actual/LOT-032-comparisons/evidence/comparison-2024.png)
- [Real-history first drawing and frozen predictions](https://github.com/yessetz/lottery-web/blob/ccc32db8519018d074e2607fa6f49b03cb459bdc/docs/tasks/actual/LOT-032-comparisons/evidence/target-2024-01-01.png)

## Live upgrade and M2 regression

A private local PostgreSQL backup (305,547 bytes and 176 archive list lines) was created and inspected before upgrade. The existing volume upgraded from `006_reconciliation` to `008_replay_comparisons` with all 1,449 confirmed draws and revisions preserved, latest 2026-12-21. All 1,449 result events remained dispatched. The startup sync requested and inserted zero draws, made zero provider calls and had zero outstanding gaps. All five services were healthy. The live browser confirmed that a 2024 preview counts 157 dates and 628 predictions with no experiment or forecast creation. The live database had zero forecasts, zero evaluations and zero replay runs during verification.

The M2 regression repaired exactly 2026-12-14 and 2026-12-19, scored the three locked tickets, and made zero second-run requests. The fixture correction preserved the original 66.67% manual score and added its 83.33% revision. Restart preserved five revisions, two forecasts and six evaluations. All three existing browser checks passed.

Local backup remains outside version control. Restore in a separate project to verify recovery before any planned change to a populated live volume. Migration downgrade guards protect existing replay records.

## Live scheduler follow-up

On 2026-12-24T17:24:28+00:00, all five services were healthy on migration `008_replay_comparisons`. Periodic sync run 201 imported one due drawing with one provider request. The confirmed count advanced from 1,449 to 1,450, with the latest confirmed drawing dated 2026-12-23. Runs 221–223 then completed with zero requested dates, zero new revisions, zero source calls and zero outstanding gaps. Database inspection confirmed 1,450 result revisions and 1,450 dispatched result events. The live forecast, evaluation and replay run counts were all zero. The three read-only browser checks passed again against the running stack. The generated API and worker contracts and TypeScript client matched the original schema hashes. All four final merged trees matched the tested implementation branches.

## Review order

| Order | Task | Repository and PR | Initial target |
|---:|---|---|---|
| 1 | LOT-030 | [API #13](https://github.com/yessetz/lottery-api/pull/13) | main |
| 2 | LOT-030 | [Analysis #9](https://github.com/yessetz/lottery-analysis/pull/9) | main |
| 3 | LOT-031 | [API #14](https://github.com/yessetz/lottery-api/pull/14) | feat/LOT-030-historical-replay |
| 4 | LOT-031 | [Analysis #10](https://github.com/yessetz/lottery-analysis/pull/10) | feat/LOT-030-historical-replay |
| 5 | LOT-032 | [API #15](https://github.com/yessetz/lottery-api/pull/15) | feat/LOT-031-baseline-models |
| 6 | LOT-032 | [Analysis #11](https://github.com/yessetz/lottery-analysis/pull/11) | feat/LOT-031-baseline-models |
| 7 | LOT-032 | [Web #9](https://github.com/yessetz/lottery-web/pull/9) | main |
| 8 | LOT-032 | [Infra #9](https://github.com/yessetz/lottery-infra/pull/9) | main |

All eight implementation PRs merged to main in the order recorded above. See the [verified merge table](../../../roadmap.md#verified-m3-implementation-merges). M4 advanced heat maps and experimental models follow.
