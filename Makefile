.PHONY: docs-check
docs-check:
	python3 scripts/check_docs.py
	node tools/docs/check.mjs

.PHONY: docs-install
docs-install:
	npm ci --prefix tools/docs --no-audit --no-fund

.PHONY: check
check: docs-check

LIVE = docker compose -p lottery-live --env-file .env.live
FIXTURE = docker compose -p lottery-fixture --env-file .env.fixture
.PHONY: config-check start start-fixture stop stop-fixture
config-check:
	docker compose config --quiet
start:
	python3 scripts/local_env.py live
	$(LIVE) up -d --build --wait db api analysis web
start-fixture:
	python3 scripts/local_env.py fixture
	$(FIXTURE) up -d --build --wait db api analysis web
stop:
	$(LIVE) stop
stop-fixture:
	$(FIXTURE) stop
