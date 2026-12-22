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

LIVE = DATA_MODE=live WEB_PORT=8080 docker compose -p lottery-live --env-file .env.live
FIXTURE = DATA_MODE=fixture WEB_PORT=8081 docker compose -p lottery-fixture --env-file .env.fixture
.PHONY: config-check start start-fixture stop stop-fixture
config-check:
	POSTGRES_PASSWORD=config-validation-only WORKER_TOKEN=config-validation-only docker compose config --quiet
start:
	python3 scripts/local_env.py live
	$(LIVE) up -d --build --wait db api analysis web
	$(LIVE) run --build --rm --no-deps sync
start-fixture:
	python3 scripts/local_env.py fixture
	$(FIXTURE) up -d --build --wait db api analysis web
	$(FIXTURE) run --build --rm --no-deps sync
stop:
	$(LIVE) stop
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
