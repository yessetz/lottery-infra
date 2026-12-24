.PHONY: docs-check
docs-check:
	python3 scripts/check_docs.py
	node tools/docs/check.mjs

.PHONY: docs-install
docs-install:
	npm ci --prefix tools/docs --no-audit --no-fund

.PHONY: check
check: docs-check config-check
	python3 scripts/check_policy.py

LIVE = python3 scripts/build_provenance.py live docker compose -p lottery-live --env-file .env.live
FIXTURE = python3 scripts/build_provenance.py fixture docker compose -p lottery-fixture --env-file .env.fixture
.PHONY: config-check start start-fixture stop stop-fixture
config-check:
	POSTGRES_PASSWORD=config-validation-only WORKER_TOKEN=config-validation-only docker compose config --quiet
start:
	python3 scripts/local_env.py live
	$(LIVE) --profile scheduler stop sync-scheduler
	$(LIVE) up -d --build --wait db api analysis web
	@status=0; $(LIVE) run --build --rm --no-deps sync || status=$$?; $(LIVE) up -d --build --wait sync-scheduler && exit $$status
start-fixture:
	python3 scripts/local_env.py fixture
	$(FIXTURE) up -d --build --wait db api analysis web
	$(FIXTURE) run --build --rm --no-deps sync
stop:
	$(LIVE) --profile scheduler stop
stop-fixture:
	$(FIXTURE) stop

.PHONY: sync sync-fixture
sync:
	$(LIVE) run --build --rm --no-deps sync
sync-fixture:
	$(FIXTURE) run --build --rm --no-deps sync

.PHONY: check-contracts e2e-install test-integration test-live
e2e-install:
	npm ci --prefix tests/e2e --no-audit --no-fund
	cd tests/e2e && npm exec -- playwright install chromium
check-contracts:
	python3 scripts/check_policy.py
	python3 scripts/check_contracts.py
test-integration:
	python3 tests/integration/run.py
test-live:
	python3 tests/integration/live.py

.PHONY: reconcile reconcile-fixture
reconcile:
	$(LIVE) run --build --rm --no-deps sync python -m app.cli reconcile
reconcile-fixture:
	$(FIXTURE) run --build --rm --no-deps sync python -m app.cli reconcile

.PHONY: test-replay test-replay-2024
test-replay:
	python3 tests/integration/replay.py
test-replay-2024:
	python3 tests/integration/replay.py --real-2024

.PHONY: test-heatmaps test-heatmaps-2024
test-heatmaps:
	python3 tests/integration/heatmaps.py
test-heatmaps-2024:
	python3 tests/integration/heatmaps.py --real-2024

.PHONY: test-experimental-models test-experimental-2024 evaluate-2025
test-experimental-models:
	python3 tests/integration/experimental_models.py fixture
test-experimental-2024:
	python3 tests/integration/experimental_models.py validation-2024
evaluate-2025:
	python3 tests/integration/experimental_models.py final-2025
