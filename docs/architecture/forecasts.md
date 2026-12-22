# Forecasts and reconciliation

## Storage

```mermaid
erDiagram
  GAMES ||--o{ EXPERIMENTS : groups
  EXPECTED_DRAWS ||--o{ FORECAST_REQUESTS : targets
  FORECAST_REQUESTS ||--o| FORECASTS : completes
  EXPERIMENTS ||--o{ FORECASTS : versions
  MODEL_VERSIONS o|--o{ FORECASTS : produces
  EXPECTED_DRAWS ||--o{ FORECASTS : targets
  FORECASTS ||--|{ FORECAST_TICKETS : freezes
  FORECASTS o|--o| FORECASTS : supersedes
  EXPECTED_DRAWS ||--o{ DRAW_REVISIONS : records
  DRAW_REVISIONS ||--o{ RESULT_EVENTS : publishes
  FORECAST_TICKETS ||--o{ EVALUATIONS : receives
  DRAW_REVISIONS ||--o{ EVALUATIONS : scores
  JOBS ||--o{ EVALUATIONS : completes
  JOBS ||--o{ SCORE_JOB_RETRIES : audits
```

Migrations 004–006 preserve M1 data and add the forecast ledger, immutable evaluations and scoring retry audit. Composite foreign keys bind requests, draws, tickets and revisions to their intended game and session. A UUID request and canonical request hash make creation idempotent. The database validates rule-version ticket ranges, exact ticket counts, and the live cutoff; the result revision and ticket constrain each evaluation. A unique ticket/revision pair and job idempotency prevent duplicate scoring. A forecast version, its tickets and evaluations are immutable. A new forecast version retains its predecessor. Generated forecasts carry seed, model version, code hash, Git SHA, dirty-source indicator and input snapshot hash. The uniform model requires no training rows and uses inclusion probabilities 5/69 and 1/26.

## User and scoring lifecycle

```mermaid
stateDiagram-v2
  [*] --> Requested
  Requested --> Locked: Manual validated before cutoff
  Requested --> Generating: Seeded request queued
  Generating --> Locked: Valid completion before cutoff
  Generating --> Expired: Cutoff passed
  Generating --> Failed: Bounded retries exhausted
  Locked --> Pending: Awaiting result or postponed
  Pending --> Void: Drawing canceled
  Pending --> Scoring: Confirmed revision
  Scoring --> Scored: Commit ticket evaluations
  Scoring --> Scoring: Retry leased job
  Scoring --> FailedScoring: Retries exhausted
  FailedScoring --> Scoring: Audited retry
  Scored --> Scoring: Explicit correction creates revision
  Expired --> [*]
  Failed --> [*]
  Void --> [*]
```

```mermaid
sequenceDiagram
  actor User
  participant Web
  participant API
  participant DB
  participant Worker
  participant Scheduler
  participant Provider
  User->>Web: Choose drawing and manual or seeded tickets
  Web->>API: Submit idempotent request
  alt manual
    API->>DB: Freeze tickets before cutoff
  else generated
    API->>DB: Queue generation
    Worker->>API: Claim generation lease
    Worker->>API: Complete uniform tickets and model provenance
    API->>DB: Freeze tickets before cutoff
  end
  Web->>API: Read forecast history
  API-->>Web: Locked forecast with null scores
  Scheduler->>DB: Compute eligible missing dates
  alt gaps
    Scheduler->>Provider: Request eligible missing dates
    Provider-->>Scheduler: Results
    Scheduler->>DB: Commit revision and result event
  else no gaps
    Scheduler->>DB: Log zero provider calls
  end
  Worker->>API: Claim scoring-capable job
  API->>DB: Dispatch events and insert idempotent scoring jobs
  Worker->>API: Complete scores for exact revision
  API->>DB: Validate and persist immutable evaluations
  Web->>API: Refresh forecast history
  API-->>Web: Current score and earlier evaluations
```

White scores use set intersection and red is independent. Overall overlap is 100 × (white hits + red hit) / 6; display rounding is to two decimals. For a multi-ticket forecast the displayed average gives every ticket equal weight. The overlap describes matched numbers and does not measure winning odds. A correction schedules scoring against its new revision while retaining each prior score.

## Synchronization operations

```mermaid
flowchart TD
  A[Start or restart] --> B[Apply migrations]
  B --> C[Start API, worker and web]
  C --> D[One-shot gap sync]
  D --> E[Start scheduler]
  E --> F[Wait interval]
  F --> G[Check due gaps and retry times]
  G --> H{Eligible gaps}
  H -->|No| I[Record zero provider calls]
  H -->|Yes| J[Fetch unresolved dates]
  J --> K{Valid result}
  K -->|Yes| L[Atomically append revision and event]
  K -->|No| M[Preserve history and back off]
  I --> F
  L --> F
  M --> F
  L --> N[Worker poll or reconcile command]
  N --> O[Lock pending events]
  O --> P[Queue unique scoring jobs and mark dispatched]
  P --> Q[Lease job and submit score]
  Q --> R{Completion}
  R -->|Accepted| S[Persist evaluations]
  R -->|Retryable| Q
  R -->|Terminal failure| T[Audit explicit retry]
  T --> Q
```

The live scheduler repeats gap-based sync every 900 seconds by default while Compose is running. The worker drains old result events as well as new ones. An event's processed timestamp records durable job dispatch, including events for drawings with no forecasts. Job status tracks scoring completion independently. Reconciliation is repeatable without drawing-provider requests. See the [local runbook](../runbooks/local.md) for commands and recovery.
