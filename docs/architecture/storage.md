# Drawing storage and jobs

```mermaid
erDiagram
  GAMES ||--o{ RULE_VERSIONS : defines
  GAMES ||--o{ EXPECTED_DRAWS : schedules
  RULE_VERSIONS ||--o{ EXPECTED_DRAWS : applies
  EXPECTED_DRAWS ||--o{ DRAW_REVISIONS : records
  DRAW_REVISIONS ||--o{ RESULT_EVENTS : emits
  GAMES ||--o{ IMPORT_RUNS : imports
  IMPORT_RUNS ||--o{ SOURCE_ATTEMPTS : logs
  IMPORT_RUNS ||--o{ QUARANTINED_RESULTS : rejects
  JOBS ||--o| HEATMAP_RESULTS : calculates
```

```mermaid
stateDiagram-v2
  [*] --> scheduled
  scheduled --> awaiting_result: time passed
  scheduled --> postponed: official exception
  awaiting_result --> postponed: official exception
  awaiting_result --> confirmed: valid result
  postponed --> confirmed: valid result
  scheduled --> canceled: official cancellation
  awaiting_result --> canceled: official cancellation
  postponed --> canceled: official cancellation
  confirmed --> confirmed: audited revision
```

```mermaid
stateDiagram-v2
  [*] --> queued
  queued --> leased: claim
  leased --> leased: heartbeat
  leased --> complete: validated result
  leased --> queued: retryable failure
  leased --> leased: lease expires and reclaimed
  leased --> failed: attempts exhausted
  complete --> [*]
  failed --> [*]
```
