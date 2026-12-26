# Lottery Lab

Local research platform for Powerball history, frequency analysis, immutable forecast scoring and historical model experiments. Use the four existing sibling repositories under the same parent directory. Docker Desktop and Compose are required. Node and Python are used by validation and integration scripts.

## Run locally

```bash
make start
make sync
make reconcile
make stop
```

`make start` creates ignored local configuration, applies migrations, starts all services and imports due unresolved dates. The live scheduler checks for eligible gaps every 15 minutes while the stack runs. Open http://localhost:8080 and select Forecasts to lock manual or seeded tickets and see automatic scores after confirmation. Select Experiments to replay historical dates and compare four baseline models and two optional methods. `make stop` preserves the live database volume.

```bash
make start-fixture
make sync-fixture
make stop-fixture
```

Fixture mode is available at http://localhost:8081 and uses a separate project, credentials and database volume. It never contacts the live provider.

## Verification

```bash
make docs-install
make check
make check-contracts
make e2e-install
make test-integration
make test-replay
make test-replay-2024
make test-heatmaps
make test-experimental-models
make test-live
```

Install web dependencies with `npm ci` in lottery-web before the contract generation check. The browser integration suite uses an isolated fixture project that is cleaned up automatically. `test-live` checks the already-running real data stack. See the [local runbook](docs/runbooks/local.md), [M2 acceptance evidence](docs/tasks/done/LOT-022-reconciliation/evidence/acceptance.md) and [M3 replay acceptance](docs/tasks/done/LOT-032-comparisons/evidence/acceptance.md).

## Repositories

- [API](https://github.com/yessetz/lottery-api): rules, source adapters, API and persistence.
- [Analysis](https://github.com/yessetz/lottery-analysis): private worker and frequency calculations.
- [Web](https://github.com/yessetz/lottery-web): typed client and dashboard.

[Task index](docs/tasks/README.md) · [Architecture](docs/architecture/system.md) · [Storage and state diagrams](docs/architecture/storage.md) · [Forecast lifecycle](docs/architecture/forecasts.md) · [Historical replay](docs/architecture/replay.md)

## Advanced research

History includes [sorted positions, temporal rates, pairs, recurrence and deviation](docs/architecture/heatmaps.md). Experiments offers two opt-in historical models alongside the original four. Read the [research methods](docs/architecture/replay.md) and [local validation runbook](docs/runbooks/local.md) before running archive checks. Use `make test-heatmaps` and `make test-experimental-models` for offline fixtures.

See the [heat map checks and timings](docs/tasks/done/LOT-040-advanced-heatmaps/README.md) and [six-model comparison](docs/tasks/done/LOT-041-experimental-models/evidence/acceptance.md). Both experimental methods remain optional. Neither showed a clear advantage over uniform in the single 2025 evaluation. Use the saved results for that period.
