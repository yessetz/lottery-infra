.PHONY: docs-check
docs-check:
	python3 scripts/check_docs.py
	node tools/docs/check.mjs

.PHONY: docs-install
docs-install:
	npm ci --prefix tools/docs --no-audit --no-fund

.PHONY: check
check: docs-check
