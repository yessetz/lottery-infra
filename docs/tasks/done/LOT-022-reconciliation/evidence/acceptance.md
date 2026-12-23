# M2 acceptance evidence

Verified 2026-12-22 UTC using the four local M2 branches. All provider data in the integration tests is synthetic. The separate live browser smoke checks use the existing real history.

## Implementation checks

| Repository | Command | Observed result |
|---|---|---|
| API | make check | 26 tests passed, 89% application coverage, lint and migration checks passed. Three dependency deprecation warnings. |
| Analysis | make check | 23 tests passed, including all twelve white/red score combinations, worker handlers, deterministic generation and probability validation. |
| Web | make check | 6 tests passed, TypeScript and production build passed. |
| Infra | make check-contracts | Public and private contract snapshots and generated TypeScript client match. |
| Infra | make test-integration | Three browser tests passed with isolated Compose, actual worker scoring and restart persistence. |
| Infra | make test-live | Two browser tests passed on real history and the new forecast page. |

Final public contract SHA-256 `5afeff7ad67ad23435e432b964e087325260f67849c90259f0c29580cce5a33c`.

Final worker contract SHA-256 `f960b32db0ab1b86a47f9d8cc6e6e5b50b45bd6f936a9981f862ea00260b0c4f`.

## Isolated integration

| Step | Observed |
|---|---|
| Cold startup | Two confirmed draws, one missing, one source call. |
| Deferred gap | Zero source calls. |
| Lock forecasts | One manual and two seeded generated tickets, two forecasts total, pending scores null. |
| Missing-date repair | Exact dates 2026-12-14 and 2026-12-19, two requested/received/inserted, four confirmed, one source call, zero outstanding. |
| Automatic scoring | Three evaluations. Manual whites 4, 12, 24, 42, 61 and red 9 against 4, 12, 31, 42, 66 and red 9. Three white hits, red hit, 66.67%. |
| No-op sync | Zero requested/inserted/source calls, four confirmed. Four draws, four revisions, four result events, three evaluations. |
| Audited correction | One requested/inserted/source call. Corrected whites 4, 12, 39, 42, 61 and red 9. Four white hits, red hit, 83.33%. Both scores retained. |
| Restart | Five revisions, two forecasts and six evaluations preserved. |
| Browser | Creation, scoring/correction, heat-map history, mobile and keyboard smoke checks passed. |
| Teardown | Removed only the unique integration project and its volume. |

Browser evidence in [Web LOT-020](https://github.com/yessetz/lottery-web/blob/5572570eae836758096fa63b3dfb202d75806767/docs/tasks/actual/LOT-020-forecast-ledger/evidence/forecast-creation.png) and [Web LOT-021](https://github.com/yessetz/lottery-web/blob/248984eb31f732067d2950eb571b33a4a8006f44/docs/tasks/actual/LOT-021-scoring/evidence/forecast-scored.png).

## Live upgrade

Before upgrading, created a private local PostgreSQL backup (240,154 bytes, 101 archive entries). The archive stays outside version control. Upgraded the existing populated volume from `003_job_completion` to `006_reconciliation`. All five services (database, API, analysis, web and scheduler) were healthy after startup.

The one-shot live sync reported 1,448 due and confirmed drawings, latest 2026-12-19, zero outstanding, zero requested, zero inserted and zero source calls. Database inspection found 1,448 confirmed draws and 1,448 preserved revisions. All 1,448 prior result events had been dispatched. The next scheduled drawing was stored separately. No live forecast or evaluation was created during verification. `make reconcile` returned `{"processed": 0, "queued": 0, "without_forecasts": 0}`.

Both live browser tests passed. The interval scheduler's zero-request path is covered in API tests. The long-running live process was healthy at startup. The live database is available at the local application's normal entry point.

## Live scheduler follow-up

On 2026-12-23T19:42:28+00:00, all five running services were healthy. Periodic run 28 imported one due drawing with one provider request and one new revision. The confirmed count increased from 1,448 to 1,449 and latest confirmed date advanced to 2026-12-21. Periodic runs 162–165 each reported zero requested, received, inserted, outstanding and source calls. Database inspection confirmed migration `006_reconciliation`, 1,449 revisions and 1,449 dispatched result events. The live ledger still had zero forecasts and zero evaluations. Re-ran `make test-live` against the running stack: both read-only browser tests passed. Re-ran `make check-contracts` using the final merged source trees: both schema hashes and the generated client matched the original acceptance results. The merged application trees were identical to the final tested feature branches.

## Review and remaining work

All eight implementation PRs merged to main in the following order. The global roadmap records their exact merge SHAs and dates.

| Order | Task | Pull request | Initial target |
|---|---|---|---|
| 1 | LOT-020 | [API #9](https://github.com/yessetz/lottery-api/pull/9) | main |
| 2 | LOT-020 | [Analysis #6](https://github.com/yessetz/lottery-analysis/pull/6) | main |
| 3 | LOT-020 | [Web #6](https://github.com/yessetz/lottery-web/pull/6) | main |
| 4 | LOT-021 | [API #10](https://github.com/yessetz/lottery-api/pull/10) | feat/LOT-020-forecast-ledger |
| 5 | LOT-021 | [Analysis #7](https://github.com/yessetz/lottery-analysis/pull/7) | feat/LOT-020-forecast-ledger |
| 6 | LOT-021 | [Web #7](https://github.com/yessetz/lottery-web/pull/7) | feat/LOT-020-forecast-ledger |
| 7 | LOT-022 | [API #11](https://github.com/yessetz/lottery-api/pull/11) | feat/LOT-021-scoring |
| 8 | LOT-022 | [Infra #7](https://github.com/yessetz/lottery-infra/pull/7) | main |

See the [verified merge table](../../../roadmap.md#verified-m2-implementation-merges). See [forecast architecture](../../../../architecture/forecasts.md). M3 replay, M4 advanced heat maps and M5 deployment remain later milestones.
