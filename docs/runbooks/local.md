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

`make start` migrates and starts services, then runs the one-shot live sync. `make sync` recomputes all due unresolved dates. On complete coverage, that records zero source calls. `make start-fixture` and `make sync-fixture` use synthetic records and a separate project. The worker uses private authenticated leases and serves calculation results through the API.

For an audited correction, run `docker compose -p lottery-live --env-file .env.live run --rm --no-deps sync python -m app.cli correct --date YYYY-MM-DD --reason "Verified official correction"` after confirming the named date and source evidence. The API preserves earlier revisions and writes a durable result event in the same transaction.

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
