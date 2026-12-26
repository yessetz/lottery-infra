# LOT-041 measured results

**Neither experimental model showed a clear advantage over uniform.** Exponential decay scored worse on white balls in both periods. Its 2025 red skill was +0.03090% with an interval spanning zero. The small positive white estimate for the regularized gap in 2024 reversed in 2025. Its final red interval was entirely negative. Both methods remain opt-in historical experiments. Live generation and the four default choices stay unchanged.

## Protocol and scope

Each year used 157 paired Powerball main drawings with seed 42 and one ticket per model per drawing. The archive supported date-only reconstruction. Exact historical availability could not be established for all revisions. Probability skill is 1 − model Brier / analytic uniform Brier for each pool. Positive skill favors the model. Intervals use 1,000 paired circular bootstrap samples of 10-draw blocks and are unadjusted for multiple comparisons. Mean overlap counts all six positions on every ticket, with unordered white matches and a separate red match.

The worker used eligible earlier revisions within the same game, session and rule. Training could include earlier draws from the evaluation year. All predictions froze before scoring against the pinned outcome. Rolling and cumulative charts are available in the restored runs. The final year is now consumed. Any future model selection requires another untouched evaluation period.

Two independent 2024 runs produced identical reports, snapshot hashes and full prediction digests. The first four model summaries exactly matched M3. The [frozen protocol](https://github.com/yessetz/lottery-infra/blob/7e506dec2ddf0ae5ae24452325b93a3678e56c26/docs/research/lot-041-protocol.json) was committed at 2026-12-24 23:34:15 UTC before the single 2025 evaluation. The runner checked the clean producer revisions and its own digest. No parameters were changed in response to the results.

| Input | Revision |
|---|---|
| Protocol and runner | `7e506dec2ddf0ae5ae24452325b93a3678e56c26` |
| API | `5d8185c65d4d54195548e426bec468948a2731af` |
| Analysis | `80185ab358351c2ea49e2089251809cd1c180065` |
| Comparison code | `f09f22729e09af4b599fee249dd169558ae08059e9e80df1d174d9f852ed699e` |

## 2024 validation

[Full aggregate results](2024-validation.json) include the parameters, source hashes and unrounded measurements. Each run used 942 tickets. The table shows one of the two identical reports.

| Model | White Brier | White skill (95% interval) | Red Brier | Red skill (95% interval) |
|---|---:|---|---:|---|
| Seeded uniform | 0.06721277 | 0.00000% (0.00000% to 0.00000%) | 0.03698225 | 0.00000% (0.00000% to 0.00000%) |
| Frequency · 30 draws | 0.06732843 | -0.17207% (-0.29822% to -0.04201%) | 0.03701410 | -0.08613% (-0.35315% to 0.16572%) |
| Frequency · 100 draws | 0.06742506 | -0.31584% (-0.47091% to -0.15870%) | 0.03701884 | -0.09893% (-0.52472% to 0.29096%) |
| Frequency · 300 draws | 0.06728532 | -0.10794% (-0.26478% to 0.04714%) | 0.03708960 | -0.29027% (-0.61011% to 0.04805%) |
| Exponential decay | 0.06729867 | -0.12781% (-0.22462% to -0.03014%) | 0.03698700 | -0.01284% (-0.23870% to 0.21129%) |
| Regularized gap | 0.06721221 | 0.00083% (-0.01992% to 0.02030%) | 0.03698459 | -0.00633% (-0.03402% to 0.01907%) |

| Model | Mean overlap | Red hits / 157 | Red hit rate | White matches per ticket, counts for 0 through 5 |
|---|---:|---:|---:|---|
| Seeded uniform | 5.308% | 5 | 3.185% | 115, 39, 3, 0, 0, 0 |
| Frequency · 30 draws | 6.051% | 4 | 2.548% | 108, 45, 4, 0, 0, 0 |
| Frequency · 100 draws | 7.325% | 5 | 3.185% | 101, 49, 6, 1, 0, 0 |
| Frequency · 300 draws | 6.369% | 5 | 3.185% | 110, 40, 6, 1, 0, 0 |
| Exponential decay | 6.900% | 5 | 3.185% | 107, 40, 10, 0, 0, 0 |
| Regularized gap | 6.688% | 7 | 4.459% | 105, 48, 4, 0, 0, 0 |

- Snapshot `99a747d6d0dd7b5f5d6480cab86a086db8affe0fe7d6e6428d7d11c343ae31f8`
- Prediction and evaluation digest `52132a733e831e5a6bede0d89b2e45a78dfd736552c9ae6a08f31ac5ed96e9cd`
- Report input hash `cebbd17df7614e4fff7dbac8f6b6eb346ece4e5edf986b3512fc0fe072c91220`

## 2025 final evaluation

[Full aggregate results](2025-final.json) cover the single 942-ticket run. The historical archive already contained the draws. Interpret the results as retrospective.

| Model | White Brier | White skill (95% interval) | Red Brier | Red skill (95% interval) |
|---|---:|---|---:|---|
| Seeded uniform | 0.06721277 | 0.00000% (0.00000% to 0.00000%) | 0.03698225 | 0.00000% (0.00000% to 0.00000%) |
| Frequency · 30 draws | 0.06733847 | -0.18701% (-0.33243% to -0.03204%) | 0.03698175 | 0.00136% (-0.25629% to 0.26350%) |
| Frequency · 100 draws | 0.06736088 | -0.22036% (-0.45842% to 0.00907%) | 0.03700525 | -0.06220% (-0.45382% to 0.35648%) |
| Frequency · 300 draws | 0.06736371 | -0.22457% (-0.41846% to -0.03013%) | 0.03699114 | -0.02405% (-0.25724% to 0.22763%) |
| Exponential decay | 0.06728925 | -0.11378% (-0.24866% to 0.02502%) | 0.03697082 | 0.03090% (-0.20232% to 0.28775%) |
| Regularized gap | 0.06722260 | -0.01463% (-0.03346% to 0.00300%) | 0.03699424 | -0.03241% (-0.05884% to -0.00817%) |

| Model | Mean overlap | Red hits / 157 | Red hit rate | White matches per ticket, counts for 0 through 5 |
|---|---:|---:|---:|---|
| Seeded uniform | 7.113% | 7 | 4.459% | 106, 42, 9, 0, 0, 0 |
| Frequency · 30 draws | 5.308% | 3 | 1.911% | 111, 45, 1, 0, 0, 0 |
| Frequency · 100 draws | 6.582% | 4 | 2.548% | 107, 42, 8, 0, 0, 0 |
| Frequency · 300 draws | 6.900% | 7 | 4.459% | 105, 46, 6, 0, 0, 0 |
| Exponential decay | 6.688% | 6 | 3.822% | 104, 49, 4, 0, 0, 0 |
| Regularized gap | 6.369% | 7 | 4.459% | 108, 45, 4, 0, 0, 0 |

- Snapshot `64822de21ac47eeb5c64db709df173fd74aeb5f561bf29492cf10e8bb3dcccfd`
- Prediction and evaluation digest `402992755b6bc5e9223f9f3395b28d126af279406724f786272d5ff8e0dda6ee`
- Report input hash `d2343edb03b692d2483255c918f652cb63f7df3b8639a3203f157faf6f6a6692`

## Verification and recovery

| Check | Outcome |
|---|---|
| API, Analysis and Web `make check` | 54, 55 and 14 tests passed. API coverage was 91%. TypeScript and Vite passed. |
| `make check-contracts` | Public and private schemas aligned with consumers, including the generated client. |
| `make test-integration` | Three browser scenarios passed with zero calls on unchanged sync, two exact repair dates, audited score correction and restart. |
| `make test-replay` and `make test-replay-2024` | Four-model fixture and 2024 regressions passed. Original 2024 input hash and aggregate metrics matched. |
| `make test-experimental-models` | [Synthetic results](synthetic.json) contain 120 ticket evaluations. The browser verified selection, budget, chart, table, target detail and narrow layout. |
| `make test-experimental-2024` | 1,884 evaluations. Matching reports and digests on both runs, including a replay submission retry. |
| One-time `make evaluate-2025` | 942 evaluations, frozen configuration and model source verified. Do not rerun. |
| Restore check | Separate disposable PostgreSQL restores returned 2 runs, 1,884 forecasts, 1,884 evaluations and 2 comparisons for 2024 and 1, 942, 942 and 1 respectively for 2025. Digests matched all three original runs. A browser reopened the restored 2024 results without creating a run. |
| Local `make start`, `make test-live` and heat map browser check | Five healthy services. Three live browser checks and the heat map scenario passed. A six-model preview estimated 157 targets and 942 tickets without creating an experiment. |

All measured archive runs used private copies with no scheduler and no provider requests. The live upgrade retained 1,450 confirmed draws, 1,450 revisions and zero live forecasts, evaluations and replays. The startup sync requested zero dates and made zero provider calls. No separate network provider smoke test was needed. Follow the [local runbook](../../../../runbooks/local.md) for backup handling. Only aggregate evidence is published.
