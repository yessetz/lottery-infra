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

## Historical experiments

Select Experiments from the web navigation. Choose historical dates, models, seed and tickets per model per drawing. Preview coverage, exclusions and the common ticket budget, then start the run. Progress and failed jobs are available under the saved experiment. Inspect paired metrics, trends, ticket distributions, individual predictions, result revision and provenance. The default 2024 calendar year is the initial validation period. The 2025 period is reserved for subsequent final evaluation after freezing model specifications.

Replay uses pinned earlier stored revisions and retains its original result revision across archive corrections. Date-only reconstruction is displayed wherever historical publication evidence is incomplete. The API controls the reveal of actual results after generation. Run creation, preview, comparison and replay recovery use the existing archive.

The equivalent private local CLI for a 2024 replay is:

```bash
docker compose -p lottery-live --env-file .env.live run --rm --no-deps sync \
  python -m app.cli replay-create --from 2024-01-01 --to 2024-12-31 \
  --models seeded-uniform-v1 frequency-30-v1 frequency-100-v1 frequency-300-v1 \
  --tickets 1 --seed 42
```

Use the returned run ID with `python -m app.cli replay-status --run-id RUN_ID` through the same Compose service. Recover terminal failures from the web view with an audit reason or use `python -m app.cli retry-replay --run-id RUN_ID --reason "Verified recovery reason"`. Keep the original worker version available while a run is in progress. Migration 007 and 008 downgrade guards protect stored replay results. Take a private backup and verify it before migration or restore operations.

`make test-replay` creates a uniquely named synthetic project with at least 300 earlier draws, exercises browser creation and scoring, then verifies a repeat after restart. `make test-replay-2024` streams a PostgreSQL archive into a private temporary file, restores it into a separate Compose project, runs the real 2024 experiment twice and checks exact reproducibility and zero replay provider calls. The archive and temporary database are removed with the test project. Only the running live database is read for the backup. `make test-live` opens the new view and previews stored history without starting an experiment.

[Replay architecture and metrics](../architecture/replay.md)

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

## Advanced heat maps

See the [analysis workflow](../architecture/heatmaps.md) for fixture and isolated real-history checks.

## Six-model validation and evaluation

```bash
make test-experimental-models
make test-experimental-2024
```

The first runs a synthetic browser scenario and a second replay with the same budget and seed. The second uses clean API and analysis checkouts and the running local archive. The private copy has no scheduler. Two independent 2024 runs must reproduce snapshots, predictions, ticket scores and reports and preserve the four M3 baseline measurements. Set `LOTTERY_MODEL_EVIDENCE` to an aggregate JSON output path. Set `LOTTERY_EXPERIMENT_SCREENSHOT` to a PNG path to capture the experiment form and chart during real validation.

**The one-time 2025 evaluation is complete.** Use the saved results under LOT-041 in the [task index](../tasks/README.md). The separate `make evaluate-2025` command is retained for audit. It accepts only the committed [research protocol](../research/lot-041-protocol.json), runner and exact clean API and analysis revisions recorded there. Never include it in CI or recurring validation. Its local final directory is reserved exclusively before a run. After evaluation use the saved evidence. A code or documentation revision can change the producer Git SHA.

Private local run archives live in `~/.local/share/lottery-lab/LOT-041/` with restricted permissions. Each validation directory and the final-2025 directory retain a PostgreSQL custom dump of the isolated ledger and an aggregate summary on success. Do not commit dumps or raw drawing histories. If execution fails inspect the logs and existing directory. Restore the preserved dump in a new isolated database, inspect run status and use the existing audited replay retry on an incomplete run with the original producer. Keep the live volume untouched. Do not repeat the final evaluation to select a different result.
