# Advanced heat maps

Use History and select Positions, Temporal, Pairs, Recurrence or Deviation. The legacy Frequency route remains available. Analysis uses confirmed local revisions, sorted whites and independent red values. Every view exposes exact counts, eligible opportunities, expectation, observed rate, difference and a table alternative. Scheduled dates remain local to the game, including postponed drawings. No provider call is needed.

```mermaid
sequenceDiagram
  actor User
  participant Web
  participant API
  participant DB
  participant Analysis
  User->>Web: Apply a date range and choose Positions
  Web->>API: GET heatmaps/positions
  API->>DB: Read rules, current revisions and unresolved dates
  alt Result cached
    API-->>Web: 200 with bounded rows and snapshot cursor
  else New calculation
    API->>DB: Deduplicate advanced_heatmap job
    API-->>Web: 202 with two-second retry
    Analysis->>API: Claim authenticated lease and read snapshot
    Analysis->>API: Submit calculated cells
    API->>DB: Validate cells and commit result
    Web->>API: Poll with same filters
    API-->>Web: 200 and result or 503 after bounded failure
  end
  Web-->>User: Inspect third slot by keyboard and compare with expectation
```

```mermaid
erDiagram
  RULE_VERSIONS ||--o{ EXPECTED_DRAWS : constrains
  EXPECTED_DRAWS ||--o{ DRAW_REVISIONS : records
  JOBS ||--o| HEATMAP_RESULTS : caches
```

`GET /api/v1/games/powerball/heatmaps/{view}` takes inclusive `from` and `to`, `session=main`, `pool`, optional `period` for temporal maps, `limit` (1–69 rows) and an optional snapshot-bound `cursor`. Use white only for positions, white or white_red for pairs and white or red elsewhere. Choose month or year for temporal maps. A stale cursor gives 422. Reload page one after changing filters or after a correction.

The existing jobs table owns leases and idempotency. Cache identity covers the algorithm, pool, period, compatible pool rules, date range, missing dates, ordered revision IDs and checksums. The cache is keyed independently of pagination. A new revision selects a new snapshot. Older cached results remain intact. Private worker jobs return exact data to the API for validation. Client requests never access the worker directly.

## Local acceptance

Run `make test-heatmaps` for synthetic gaps, repeat requests, correction, keyboard and mobile checks, restart and isolated teardown. Run `make test-heatmaps-2024` with a running live database to restore a private copy and validate all eleven combinations. Each creates a random project and removes only its own volume. The scheduler is never started. The real archive copy runs without a sync command. Set `LOTTERY_MAP_EVIDENCE` to an output JSON path or `LOTTERY_MAP_SCREENSHOT` to a PNG path to collect aggregates and screenshots.
