# Reserved global task IDs

| ID | Title | Milestone | Owners | Review PRs |
|---|---|---|---|---|
| LOT-001 | Governance and task system | M0 | yessetz/lottery-infra, yessetz/lottery-api, yessetz/lottery-analysis, yessetz/lottery-web | [infra #1](https://github.com/yessetz/lottery-infra/pull/1), [api #1](https://github.com/yessetz/lottery-api/pull/1), [analysis #1](https://github.com/yessetz/lottery-analysis/pull/1), [web #1](https://github.com/yessetz/lottery-web/pull/1) |
| LOT-002 | Scaffolds and CI | M0 | yessetz/lottery-infra, yessetz/lottery-api, yessetz/lottery-analysis, yessetz/lottery-web | [infra #2](https://github.com/yessetz/lottery-infra/pull/2), [api #2](https://github.com/yessetz/lottery-api/pull/2), [analysis #2](https://github.com/yessetz/lottery-analysis/pull/2), [web #2](https://github.com/yessetz/lottery-web/pull/2) |
| LOT-003 | Compose | M0 | yessetz/lottery-infra | [infra #3](https://github.com/yessetz/lottery-infra/pull/3) |
| LOT-010 | Rules and schema | M1 | yessetz/lottery-api | [api #3](https://github.com/yessetz/lottery-api/pull/3) |
| LOT-011 | History sync | M1 | yessetz/lottery-api | [api #4](https://github.com/yessetz/lottery-api/pull/4) |
| LOT-012 | Draws API | M1 | yessetz/lottery-api | [api #5](https://github.com/yessetz/lottery-api/pull/5) |
| LOT-013 | Frequency analysis | M1 | yessetz/lottery-api, yessetz/lottery-analysis | [api #6](https://github.com/yessetz/lottery-api/pull/6), [analysis #3](https://github.com/yessetz/lottery-analysis/pull/3) |
| LOT-014 | Dashboard | M1 | yessetz/lottery-web | [web #3](https://github.com/yessetz/lottery-web/pull/3) |
| LOT-015 | Integration | M1 | yessetz/lottery-infra | [infra #4](https://github.com/yessetz/lottery-infra/pull/4) |
| LOT-020 | Forecast ledger | M2 | yessetz/lottery-api, yessetz/lottery-analysis, yessetz/lottery-web | [api #9](https://github.com/yessetz/lottery-api/pull/9), [analysis #6](https://github.com/yessetz/lottery-analysis/pull/6), [web #6](https://github.com/yessetz/lottery-web/pull/6) |
| LOT-021 | Scoring | M2 | yessetz/lottery-api, yessetz/lottery-analysis, yessetz/lottery-web | [api #10](https://github.com/yessetz/lottery-api/pull/10), [analysis #7](https://github.com/yessetz/lottery-analysis/pull/7), [web #7](https://github.com/yessetz/lottery-web/pull/7) |
| LOT-022 | Reconciliation | M2 | yessetz/lottery-api, yessetz/lottery-infra | [api #11](https://github.com/yessetz/lottery-api/pull/11), [infra #7](https://github.com/yessetz/lottery-infra/pull/7) |
| LOT-030 | Replay | M3 | yessetz/lottery-api, yessetz/lottery-analysis | [API #13](https://github.com/yessetz/lottery-api/pull/13), [Analysis #9](https://github.com/yessetz/lottery-analysis/pull/9) |
| LOT-031 | Baseline models | M3 | yessetz/lottery-api, yessetz/lottery-analysis | [API #14](https://github.com/yessetz/lottery-api/pull/14), [Analysis #10](https://github.com/yessetz/lottery-analysis/pull/10) |
| LOT-032 | Comparisons | M3 | yessetz/lottery-api, yessetz/lottery-analysis, yessetz/lottery-web, yessetz/lottery-infra | [API #15](https://github.com/yessetz/lottery-api/pull/15), [Analysis #11](https://github.com/yessetz/lottery-analysis/pull/11), [Web #9](https://github.com/yessetz/lottery-web/pull/9), [Infra #9](https://github.com/yessetz/lottery-infra/pull/9) |
| LOT-040 | Advanced heat maps | M4 | yessetz/lottery-api, yessetz/lottery-analysis, yessetz/lottery-web, yessetz/lottery-infra | [API #17](https://github.com/yessetz/lottery-api/pull/17) → [Analysis #13](https://github.com/yessetz/lottery-analysis/pull/13) → [Web #11](https://github.com/yessetz/lottery-web/pull/11) → [Infra #11](https://github.com/yessetz/lottery-infra/pull/11) |
| LOT-041 | Experimental models | M4 | yessetz/lottery-api, yessetz/lottery-analysis, yessetz/lottery-web, yessetz/lottery-infra | [API #18](https://github.com/yessetz/lottery-api/pull/18) → [Analysis #14](https://github.com/yessetz/lottery-analysis/pull/14) → [Web #12](https://github.com/yessetz/lottery-web/pull/12) → [Infra #12](https://github.com/yessetz/lottery-infra/pull/12) |
| LOT-050 | AWS review | M5 | yessetz/lottery-infra | Planned |
| LOT-051 | Deployment | M5 | yessetz/lottery-infra | Planned |

## Dependency order

```mermaid
flowchart TD
  T001[LOT-001 governance] --> T002[LOT-002 scaffolds]
  T002 --> T003[LOT-003 Compose]
  T003 --> T010[LOT-010 rules]
  T010 --> T011[LOT-011 sync]
  T011 --> T012[LOT-012 API]
  T012 --> T013[LOT-013 worker]
  T013 --> T014[LOT-014 dashboard]
  T014 --> T015[LOT-015 integration]
  T015 --> T020[LOT-020 forecast ledger]
  T020 --> T021[LOT-021 scoring]
  T021 --> T022[LOT-022 reconciliation]
  T022 --> T030[LOT-030 replay]
  T030 --> T031[LOT-031 baselines]
  T031 --> T032[LOT-032 comparisons]
  T032 --> T040[LOT-040 advanced heat maps]
  T040 --> T041[LOT-041 experimental models]
  T040 --> T050[LOT-050 AWS review]
  T041 --> T050
  T050 --> Approve{User approves provisioning}
  Approve -->|Yes| T051[LOT-051 deployment]
```

## Verified LOT-001 governance merges

- [lottery-infra #1](https://github.com/yessetz/lottery-infra/pull/1) · `ccfac2e435732cd1057e5b8c2d96380f29d78abc` · 2026-12-21T02:44:11Z
- [lottery-api #1](https://github.com/yessetz/lottery-api/pull/1) · `f5c41bec79e012270049ca1c25897e5b6c1aae30` · 2026-12-21T02:44:20Z
- [lottery-analysis #1](https://github.com/yessetz/lottery-analysis/pull/1) · `d45857ba2b78110d6cf9b458c06d27f705e32643` · 2026-12-21T02:44:26Z
- [lottery-web #1](https://github.com/yessetz/lottery-web/pull/1) · `73b5343cbc0e74abeac14b3e5c0a5aa140aea694` · 2026-12-21T02:44:34Z

## Verified LOT-002 scaffolds merges

- [lottery-infra #2](https://github.com/yessetz/lottery-infra/pull/2) · `5563fa9a68dc72ece711014f7b78f4a455155c3c` · 2026-12-21T02:52:48Z
- [lottery-api #2](https://github.com/yessetz/lottery-api/pull/2) · `7fe997aaf2cd1ef8f8e1eb7a1ec4761aa4cd4830` · 2026-12-21T02:52:54Z
- [lottery-analysis #2](https://github.com/yessetz/lottery-analysis/pull/2) · `b99eb4f138702e6d9435638c27aa50f439b7089c` · 2026-12-21T02:53:02Z
- [lottery-web #2](https://github.com/yessetz/lottery-web/pull/2) · `a52b1864563d09cecd56cafaf87eb91eb9dac474` · 2026-12-21T02:53:10Z

## Verified LOT-003 Compose merge

- [lottery-infra #3](https://github.com/yessetz/lottery-infra/pull/3) · `090db56cece73ef80b597a487a1d7b4a13381b4d` · 2026-12-21T03:02:36Z


## M0 documentation closeout merged

- [lottery-infra closeout](https://github.com/yessetz/lottery-infra/pull/5) · `9bc482309645d5a0495d5b05489d366e8e72a82b` · 2026-12-21T03:06:30Z
- [lottery-api closeout](https://github.com/yessetz/lottery-api/pull/7) · `06eed9d1a4665ac7bf9d0c28a8f46c6cd9e15171` · 2026-12-21T03:06:35Z
- [lottery-analysis closeout](https://github.com/yessetz/lottery-analysis/pull/4) · `345f7c0cdb5ad6a0bec878651981b9e966e0889f` · 2026-12-21T03:06:40Z
- [lottery-web closeout](https://github.com/yessetz/lottery-web/pull/4) · `4d9f012e6a37cbbeedf77a4a95f97b95680df972` · 2026-12-21T03:06:46Z

M0 implementation and documentation closeout have merged. M1 starts at LOT-010.

## Verified M1 implementation merges

| Task | Repository and PR | Merged SHA | UTC merge time |
|---|---|---|---|
| LOT-010 | [lottery-api #3](https://github.com/yessetz/lottery-api/pull/3) | `460f0a99aa754f850ef4e5161f74710710ac7a82` | 2026-12-21T03:14:16Z |
| LOT-011 | [lottery-api #4](https://github.com/yessetz/lottery-api/pull/4) | `011f5003d6ce15e93211a9c07489e78e356e9cf4` | 2026-12-21T03:20:28Z |
| LOT-012 | [lottery-api #5](https://github.com/yessetz/lottery-api/pull/5) | `7e76c73aa51f154ad49129227d80a9af6b918184` | 2026-12-21T03:56:57Z |
| LOT-013 | [lottery-api #6](https://github.com/yessetz/lottery-api/pull/6) | `d64defc6f5cfcb2ca08d8493eb122d6d1ea3d559` | 2026-12-21T03:59:54Z |
| LOT-013 | [lottery-analysis #3](https://github.com/yessetz/lottery-analysis/pull/3) | `da8b25a84935cf817cba51fe4b12e784de2f64e9` | 2026-12-21T04:02:38Z |
| LOT-014 | [lottery-web #3](https://github.com/yessetz/lottery-web/pull/3) | `7ad760b4d73c5dc66f43155c542acd3f8441f872` | 2026-12-21T04:06:29Z |
| LOT-015 | [lottery-infra #4](https://github.com/yessetz/lottery-infra/pull/4) | `a3d4f34d5cc680ce2e594103629380a96fa4fe31` | 2026-12-22T02:47:12Z |

All M1 implementation PRs merged. Local acceptance is complete. Merge the scoped M1 documentation closeouts to finish status recording. LOT-020 is the next implementation task.

## Verified M2 implementation merges

| Task | Repository and PR | Merged SHA | UTC merge time |
|---|---|---|---|
| LOT-020 | [lottery-api #9](https://github.com/yessetz/lottery-api/pull/9) | `e9db72136d29650852e773cf2fbf9bb336a27d9b` | 2026-12-22T04:00:18Z |
| LOT-020 | [lottery-analysis #6](https://github.com/yessetz/lottery-analysis/pull/6) | `b24752a0783afd5ba43416062787da865cfb27b9` | 2026-12-22T04:10:02Z |
| LOT-020 | [lottery-web #6](https://github.com/yessetz/lottery-web/pull/6) | `575e39b40e4eb0487ca14d655ed7c393460e796e` | 2026-12-22T04:30:16Z |
| LOT-021 | [lottery-api #10](https://github.com/yessetz/lottery-api/pull/10) | `f4067db1557e372db61a9d0c4407e11e14ce9da2` | 2026-12-22T23:46:12Z |
| LOT-021 | [lottery-analysis #7](https://github.com/yessetz/lottery-analysis/pull/7) | `f486e5781dbf43f2c09dfdc03a7caeff9991765f` | 2026-12-23T02:46:54Z |
| LOT-021 | [lottery-web #7](https://github.com/yessetz/lottery-web/pull/7) | `0273d12385dea7687f81d54b8904c5553620b586` | 2026-12-23T16:45:30Z |
| LOT-022 | [lottery-api #11](https://github.com/yessetz/lottery-api/pull/11) | `a68f2654dd2ba4a0e72d7e60186e33062ff990c3` | 2026-12-23T19:40:27Z |
| LOT-022 | [lottery-infra #7](https://github.com/yessetz/lottery-infra/pull/7) | `c46f0635789e21e70f460bfcc6c40ce9ccd7d996` | 2026-12-23T19:40:53Z |

All eight M2 implementation PRs merged to main. See the [M2 integration record](done/LOT-022-reconciliation/README.md) for acceptance and live reconciliation evidence. The M2 documentation closeouts also merged, including [API #12](https://github.com/yessetz/lottery-api/pull/12), [Analysis #8](https://github.com/yessetz/lottery-analysis/pull/8), [Web #8](https://github.com/yessetz/lottery-web/pull/8), and [Infra #8](https://github.com/yessetz/lottery-infra/pull/8). M3 begins from the verified merged baseline.

## Verified M3 implementation merges

| Task | Repository and PR | Merged SHA | UTC merge time |
|---|---|---|---|
| LOT-030 | [lottery-api #13](https://github.com/yessetz/lottery-api/pull/13) | `f08a09e1e0622d05de9b92c25b952e1894861a20` | 2026-12-23T21:35:11Z |
| LOT-030 | [lottery-analysis #9](https://github.com/yessetz/lottery-analysis/pull/9) | `f032a14b32192efa684151c6cd18073e8b600ed8` | 2026-12-24T01:40:41Z |
| LOT-031 | [lottery-api #14](https://github.com/yessetz/lottery-api/pull/14) | `d29c4d5a07c99fb76d2750f7bb43e3edc3082bcb` | 2026-12-24T15:45:14Z |
| LOT-031 | [lottery-analysis #10](https://github.com/yessetz/lottery-analysis/pull/10) | `43d96f7ee5974547d08eda48809471d1855359c6` | 2026-12-24T15:45:45Z |
| LOT-032 | [lottery-api #15](https://github.com/yessetz/lottery-api/pull/15) | `bf9579f325858b69ba68789b48daffa25521c30c` | 2026-12-24T17:16:49Z |
| LOT-032 | [lottery-analysis #11](https://github.com/yessetz/lottery-analysis/pull/11) | `75259b70768d5a6209d67d4c98de0b85c6201bc2` | 2026-12-24T17:17:35Z |
| LOT-032 | [lottery-web #9](https://github.com/yessetz/lottery-web/pull/9) | `d131d9a35fa8d4dee16c03963654a392eafb7778` | 2026-12-24T17:18:04Z |
| LOT-032 | [lottery-infra #9](https://github.com/yessetz/lottery-infra/pull/9) | `3a83d59c9be22df84b82b2677020034668ff5c6f` | 2026-12-24T17:22:48Z |

All eight M3 implementation PRs merged to main. See the [M3 integration record](done/LOT-032-comparisons/README.md) for measured acceptance and the live follow-up. M3 closeouts merged in [API #16](https://github.com/yessetz/lottery-api/pull/16), [Analysis #12](https://github.com/yessetz/lottery-analysis/pull/12), [Web #10](https://github.com/yessetz/lottery-web/pull/10) and [Infra #10](https://github.com/yessetz/lottery-infra/pull/10).

## Verified M4 implementation merges

All eight PRs merged into `main`. At each merge the file tree matched the reviewed branch. The branch, PR and main builds passed for every change.

| Task | Repository and PR | Merged SHA | UTC merge time |
|---|---|---|---|
| LOT-040 | [lottery-api #17](https://github.com/yessetz/lottery-api/pull/17) | [`880a9d69571e21c094313e67a8123c802d69f0c3`](https://github.com/yessetz/lottery-api/commit/880a9d69571e21c094313e67a8123c802d69f0c3) | 2026-12-25T04:54:38Z |
| LOT-040 | [lottery-analysis #13](https://github.com/yessetz/lottery-analysis/pull/13) | [`cb42dff2da585f850605e66a79678a3635687a84`](https://github.com/yessetz/lottery-analysis/commit/cb42dff2da585f850605e66a79678a3635687a84) | 2026-12-25T04:56:42Z |
| LOT-040 | [lottery-web #11](https://github.com/yessetz/lottery-web/pull/11) | [`11947707f7aa176cda1268a4475aeb3299f2aefc`](https://github.com/yessetz/lottery-web/commit/11947707f7aa176cda1268a4475aeb3299f2aefc) | 2026-12-25T04:58:25Z |
| LOT-040 | [lottery-infra #11](https://github.com/yessetz/lottery-infra/pull/11) | [`da326eab12436166f66389975647fb6c5af711dc`](https://github.com/yessetz/lottery-infra/commit/da326eab12436166f66389975647fb6c5af711dc) | 2026-12-25T05:00:09Z |
| LOT-041 | [lottery-api #18](https://github.com/yessetz/lottery-api/pull/18) | [`f4588dee828fb7073ac7f4f7795d84a1d25860d6`](https://github.com/yessetz/lottery-api/commit/f4588dee828fb7073ac7f4f7795d84a1d25860d6) | 2026-12-25T05:01:39Z |
| LOT-041 | [lottery-analysis #14](https://github.com/yessetz/lottery-analysis/pull/14) | [`cefbce79b430a8642f5a796ad70cb975f77b288c`](https://github.com/yessetz/lottery-analysis/commit/cefbce79b430a8642f5a796ad70cb975f77b288c) | 2026-12-25T20:34:49Z |
| LOT-041 | [lottery-web #12](https://github.com/yessetz/lottery-web/pull/12) | [`4010619f0730d59476eaa5262a8f93be6f9bb31e`](https://github.com/yessetz/lottery-web/commit/4010619f0730d59476eaa5262a8f93be6f9bb31e) | 2026-12-25T20:39:06Z |
| LOT-041 | [lottery-infra #12](https://github.com/yessetz/lottery-infra/pull/12) | [`f23b7630901c0cfcba1b94e9c55c37198628c6d8`](https://github.com/yessetz/lottery-infra/commit/f23b7630901c0cfcba1b94e9c55c37198628c6d8) | 2026-12-26T16:14:06Z |

- [LOT-040](done/LOT-040-advanced-heatmaps/README.md) covers five heat maps and [eleven measured configurations](done/LOT-040-advanced-heatmaps/evidence/maps-2024.json). White positions refer to sorted ranks.
- [LOT-041](done/LOT-041-experimental-models/README.md) compares six historical models. The [paired results and backup verification](done/LOT-041-experimental-models/evidence/acceptance.md) cover two matching 2024 runs and the single frozen 2025 evaluation. Neither experimental method showed a clear advantage over uniform.

The next planned task is LOT-050, the AWS cost and security review. Provisioning requires separate approval.
