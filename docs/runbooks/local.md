# Local startup

Run `make start` from lottery-infra with the four sibling repositories checked out on compatible task branches. The web entry is http://localhost:8080. Run `make start-fixture` for the separate synthetic project at http://localhost:8081. Local secrets are generated once and retained in ignored, mode-specific files.

`make stop` and `make stop-fixture` preserve named data volumes. Database and worker have no host ports. Compose checks readiness before starting dependent services.

```mermaid
flowchart TD
  A[Start database] --> B[Migration service]
  B --> C[API ready]
  C --> D[Worker ready]
  C --> E[Web ready]
  B -->|Failure| F[Inspect migration logs]
  F --> B
```

## History and analysis

`make start` migrates and starts services, then runs the one-shot live sync and starts the periodic sync scheduler. `make sync` recomputes all due unresolved dates. On complete coverage, that records zero source calls. `make start-fixture` and `make sync-fixture` use synthetic records and a separate project. The worker uses private authenticated leases and serves calculation results through the API.

For an audited correction, run `docker compose -p lottery-live --env-file .env.live run --rm --no-deps sync python -m app.cli correct --date YYYY-MM-DD --reason "Verified official correction"` after confirming the named date and source evidence. The API preserves earlier revisions and writes a durable result event in the same transaction.

## Forecasts and reconciliation

Open Forecasts in the local web application, choose a future eligible drawing, and lock either a manual ticket or seeded uniform tickets. Scores remain empty while the result is outstanding. After confirmation, the worker scores each locked ticket, and the web view refreshes automatically. To revise a forecast before cutoff, create a new version. The ledger retains previous versions and evaluation revisions.

The live scheduler waits 900 seconds between runs by default. Set `SYNC_INTERVAL_SECONDS` in the live environment to adjust the interval (10–86400 seconds). The fixture stack uses explicit synchronization for reproducibility. Run `make sync` for an immediate eligible-gap check. Run `make reconcile` to dispatch pending result events without contacting the drawing provider. The isolated equivalent is `make reconcile-fixture`.

Scoring jobs retry via authenticated worker leases. After identifying a terminal scoring failure and correcting its cause, explicitly requeue the job with an audit reason.

```bash
docker compose -p lottery-live --env-file .env.live run --rm --no-deps sync \
  python -m app.cli retry-score --job-id JOB_ID --reason "Verified recovery reason"
```

Use the actual failed job ID. Inspect service logs with `docker compose -p lottery-live --env-file .env.live logs api analysis sync-scheduler`. A processed result event means its scoring jobs were durably dispatched. Their job status indicates completion. Repeated reconciliation preserves existing evaluations.

Before upgrading an existing stack, back up the live database to a private local path outside the repositories and verify the archive with `pg_restore --list`. Stop services before a planned restoration, preserve the existing volume and verify restoration in an isolated database before changing live data. The migrations add tables without rewriting prior draw revisions.

[Forecast storage and lifecycle diagrams](../architecture/forecasts.md)

## Acceptance and recovery

Run `make config-check`, `make check-contracts`, `make e2e-install`, `make test-integration`, and `make test-live` from lottery-infra. The integration runner creates a uniquely named fixture project and removes only that project's containers and volumes. `test-live` verifies the running live stack, without calling the drawing provider. `make stop` preserves history. Migrations are tested from empty and through downgrade/re-upgrade in disposable databases. Preserve a database backup before any destructive schema downgrade on a populated database.

```mermaid
sequenceDiagram
  actor User
  participant Compose
  participant DB
  participant Sync
  participant Provider
  participant API
  participant Worker
  participant Browser
  User->>Compose: make start
  Compose->>DB: migrate
  Compose->>Sync: one-shot import
  Sync->>DB: compute eligible gaps
  alt missing dates
    Sync->>Provider: only missing dates
    Provider-->>Sync: results
    Sync->>DB: revisions and result events
  else complete coverage
    Sync->>DB: zero-request run
  end
  User->>Browser: open local dashboard
  Browser->>API: draws and coverage
  Browser->>API: heat map date range
  Worker->>API: claim and calculate
  Worker->>API: complete leased job
  API-->>Browser: both pool results
```
