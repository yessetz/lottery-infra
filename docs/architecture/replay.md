# Historical replay and model comparisons

Historical experiments use the stored archive and the existing forecast and evaluation ledger. PostgreSQL is private. The API selects and persists inputs, enforces constraints and owns writes. The analysis container receives leased calculation jobs. The existing synchronization scheduler continues maintaining the live drawing history and dispatches live scoring events.

```mermaid
flowchart LR
  U[Browser Experiments] --> W[Web proxy]
  W --> A[API replay and forecast routes]
  A --> D[(PostgreSQL)]
  A --> J[Private job leases]
  J --> M[Analysis worker]
  M -->|Validated calculations| A
  S[Live scheduler] --> P[Drawing provider]
  S --> D
  D -->|Result events| A
```

## Schema and immutable inputs

```mermaid
erDiagram
  REPLAY_RUNS ||--|{ REPLAY_MODELS : selects
  REPLAY_RUNS ||--|{ REPLAY_TARGETS : pins
  REPLAY_MODELS ||--|| EXPERIMENTS : groups
  REPLAY_TARGETS ||--o{ REPLAY_STEPS : requires
  REPLAY_MODELS ||--o{ REPLAY_STEPS : generates
  DRAW_REVISIONS o|--o{ REPLAY_TARGETS : evaluates
  EXPECTED_DRAWS o|--o{ REPLAY_TARGETS : identifies
  REPLAY_STEPS ||--|| FORECAST_REQUESTS : requests
  REPLAY_STEPS ||--o| FORECASTS : freezes
  MODEL_VERSIONS o|--o{ REPLAY_MODELS : binds
  FORECASTS ||--|{ FORECAST_TICKETS : contains
  FORECAST_TICKETS ||--o{ EVALUATIONS : receives
  DRAW_REVISIONS ||--o{ EVALUATIONS : scores
  REPLAY_RUNS ||--o| REPLAY_COMPARISONS : summarizes
  JOBS ||--o| REPLAY_COMPARISONS : produces
  REPLAY_RUNS ||--o{ REPLAY_JOB_RETRIES : audits
```

Migration 007 adds replay runs, per-run model configurations, targets, pinned history revision ID arrays, generation/scoring steps and retry records. It adds a request mode and composite forecast/request mode foreign key. Replay-specific constraints bind forecasts to their run, experiment, target, seed, input range, model version and ticket count, and evaluations to the exact scoring job and target revision. Live cutoff checks remain active in the ledger. Migration 008 adds one immutable comparison report per run, with a unique leased job and input hash.

At creation, the API reads stored drawing revisions, selects all eligible results for each target and hashes the manifest. It pins both the target result revision and the earlier training revision IDs. The latest eligible revision uses known publication time, or a verified retrieval timestamp before the historical cutoff. For an initial archived revision with no publication timestamp and a later retrieval, the earlier drawing date is a reconstruction assumption. Later corrections with unknown publication require retrieval by the cutoff. The run discloses date-only reconstruction. Strict scheduled-date order, actual drawing times when known, and matching game, session and effective rule version constrain the history. Missing results, canceled or pending drawings and insufficient history are recorded as exclusions. All selected models use the exact same eligible dates. The 2024 archive has no known historical publication timestamps in the current dataset.

## Replay lifecycle

```mermaid
stateDiagram-v2
  [*] --> Queued
  Queued --> Generating
  Generating --> Frozen: All target forecasts committed
  Frozen --> Scoring: Queue pinned scoring jobs
  Scoring --> Evaluated: All ticket scores committed
  Evaluated --> Generating: Next target
  Evaluated --> Comparing: Last eligible target
  Queued --> Comparing: No eligible targets
  Comparing --> Completed: Report committed
  Generating --> Failed: Retries exhausted
  Scoring --> Failed: Retries exhausted
  Comparing --> Failed: Retries exhausted
  Failed --> Queued: Audited recovery
  Completed --> [*]
```

```mermaid
sequenceDiagram
  actor User
  participant Web
  participant API
  participant DB
  participant Worker
  User->>Web: Choose historical dates, models, seed and equal budget
  Web->>API: Preview
  API->>DB: Read eligible history
  API-->>Web: Coverage and exclusions
  Web->>API: Create idempotent run
  API->>DB: Pin revisions, model specs and seeds
  loop Each eligible target
    Worker->>API: Claim generation lease
    API-->>Worker: Only earlier draws and model config
    Worker->>API: Submit tickets and probability estimates
    API->>DB: Freeze forecast and model provenance
    Note over API,DB: Wait until all selected models are frozen
    Worker->>API: Claim scoring job
    API-->>Worker: Frozen ticket and pinned result
    Worker->>API: Submit overlap
    API->>DB: Persist ticket evaluations
  end
  Worker->>API: Claim comparison job
  API-->>Worker: Paired frozen probabilities and scores
  Worker->>API: Return versioned comparison
  API->>DB: Save immutable report
  Web->>API: Read comparison, trend and drawing details
  API-->>Web: Report and pinned results
```

One chronological target per replay run is released at a time. All model predictions for that target commit before scoring jobs can expose its outcome. Existing job leases fence completions and retries; progression is transactional. Failed generation, scoring or comparison jobs can be recovered with an explicit reason. Existing completed replay runs acquire a comparison job when a comparison-capable worker claims. Live result events only dispatch live scores. A corrected archive creates a new source revision; existing replay targets, forecasts and reports retain their pinned revisions. Live and frequency jobs have claim priority.

## Baseline models and measurement

```mermaid
flowchart TD
  A[Earlier revision snapshot] --> B{Model configuration}
  B -->|Uniform| C[Fair inclusion probabilities]
  B -->|Window 30, 100 or 300| D[Count each number separately by pool]
  D --> E[Shrink frequency toward uniform with strength 100]
  C --> F[Generate seeded uniform tickets]
  E --> G[Sample fixed-size integer weights and independent red]
  F --> H[Freeze probability vectors and all tickets]
  G --> H
  H --> I[Reveal exact result]
  I --> J[White set intersection and red hit]
  I --> K[Per-pool Brier and uniform reference]
  J --> L[All-ticket overlap distribution and hit rate]
  K --> M[Cumulative and rolling skill]
  M --> N[Paired circular block bootstrap]
  L --> O[Immutable comparison report]
  N --> O
```

Each fixed-window frequency estimate is (hits + 100 × fair inclusion probability) / (window size + 100). White inclusion weights sum to five and red to one for current Powerball rules. Integer systematic sampling over randomly ordered intervals preserves exact white marginal probabilities and distinct selections; the red value uses an independent sample. Uniform uses the existing seeded random generator.

Per-date Brier averages squared error over the eligible numbers of each pool. Brier skill compares mean Brier on paired targets with the corresponding analytic uniform reference. The report includes per-date, cumulative and rolling-30 skill, an equal-budget white hit distribution, red hit rate and mean overlap. Uncertainty uses 1,000 seeded circular moving-block resamples of paired dates, up to ten targets per block, and 2.5th and 97.5th percentile skill. Empty or single-target runs have no uncertainty interval. A model's Git SHA and source checksum bind the generation provenance. The report also records its own code hash, algorithm version, input hash and seed.

Use 2024 for initial validation. Reserve 2025 as the final evaluation period after the experimental model specifications are frozen. Position-specific and other advanced heat maps and further models are tracked in M4.

## Task dependencies and operations

```mermaid
flowchart TD
  A[LOT-030 API persistence] --> B[LOT-030 Analysis replay worker]
  A --> C[LOT-031 API model registry]
  B --> D[LOT-031 Analysis baselines]
  C --> D
  D --> E[LOT-032 API comparison contract]
  E --> F[LOT-032 Analysis comparison worker]
  E --> G[LOT-032 Web Experiments]
  F --> H[LOT-032 Infra isolated acceptance]
  G --> H
  H --> I[Review and milestone closeout]
```

See [live synchronization and prediction lifecycle](forecasts.md), [local startup and recovery](../runbooks/local.md), and the [M3 acceptance task](../tasks/done/LOT-032-comparisons/README.md).

## LOT-041 experimental replay

The four M3 models stay checked by default. In Experiments opt into Exponential decay or Regularized gap. Preview uses the largest selected training window to exclude insufficient histories for all selected methods together. The replay-only catalog carries the parameter values through creation, generation, frozen predictions and run details. The private worker returns integer-weighted inclusion estimates, sampled tickets and any censored gap indicators. The API independently derives the expected probabilities before accepting a result. The live generator remains seeded uniform.

```mermaid
flowchart TD
  A[Pin compatible earlier 300 draws] --> B[Select registered model and parameters]
  B --> C[Age weights with half-life 30]
  C --> D[Add 100 fair draws]
  B --> E[Record gap or unseen indicator]
  E --> F[Cap at 30 then mix with 90 percent uniform]
  B --> G[Four original baselines]
  D --> H[Verify integer interval sums]
  F --> H
  H --> I[Sample seeded distinct whites and independent red]
  G --> J[Check all returned probabilities in API]
  I --> J
  J -->|Invalid| K[Reject completion and retry within lease policy]
  K --> B
  J -->|Valid| L[Freeze all target predictions]
  L --> M[Reveal pinned result and score all tickets]
  M --> N[Report paired Brier skill and overlap separately]
```

The decay model uses 10⁹ as its fixed-point scale. Weight at age a equals round(10⁹ × 2^(−a/30)). Normalize each pool's weighted inclusion counts after adding a 100-draw uniform prior. The gap model counts eligible misses since a hit. It gives number i the score uᵢ = 30 + min(gap,30) and probability 0.9k/M + 0.1kuᵢ/Σu, for k selected from M. Never-observed values receive the cap, with their identities recorded in the forecast. These hypotheses do not establish an advantage on independent fair drawings.

```stateDiagram-v2
  [*] --> Fixture
  Fixture --> Validation: Two seeded smoke runs
  Validation --> Validation: Independent repeat on 2024
  Validation --> Frozen: Digests and reports match
  Frozen --> Reserved: Verify committed protocol and source
  Reserved --> Evaluating: Isolated 2025 archive
  Evaluating --> Preserved: Export report and private backup
  Evaluating --> Interrupted: Preserve available run and diagnose
  Interrupted --> Preserved: Recover the original run
  Preserved --> [*]
```

The 2025 period is historical and was reserved for model evaluation. Winning numbers already exist in the local archive. During generation the worker sees only prior eligible revisions. Once aggregate results are available the period is consumed. Any further design or model selection needs a different untouched period. Pairing and intervals describe uncertainty in this sample. No adjustment is made for testing multiple models or pools.
