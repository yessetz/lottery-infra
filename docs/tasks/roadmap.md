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
| LOT-020 | Forecast ledger | M2 | yessetz/lottery-api, yessetz/lottery-web | Planned |
| LOT-021 | Scoring | M2 | yessetz/lottery-api, yessetz/lottery-analysis, yessetz/lottery-web | Planned |
| LOT-022 | Reconciliation | M2 | yessetz/lottery-api, yessetz/lottery-web | Planned |
| LOT-030 | Replay | M3 | yessetz/lottery-api, yessetz/lottery-analysis | Planned |
| LOT-031 | Baseline models | M3 | yessetz/lottery-analysis | Planned |
| LOT-032 | Comparisons | M3 | yessetz/lottery-api, yessetz/lottery-analysis, yessetz/lottery-web | Planned |
| LOT-040 | Advanced heat maps | M4 | yessetz/lottery-api, yessetz/lottery-analysis, yessetz/lottery-web | Planned |
| LOT-041 | Experimental models | M4 | yessetz/lottery-api, yessetz/lottery-analysis, yessetz/lottery-web | Planned |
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
  T032 --> T041[LOT-041 experimental models]
  T040 --> T050[LOT-050 AWS review]
  T041 --> T050
  T050 --> Approve{User approves provisioning}
  Approve -->|Yes| T051[LOT-051 deployment]
```
