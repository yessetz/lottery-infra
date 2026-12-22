# M0/M1 local acceptance

Observed on December 20, 2026 (Eastern Time). Workspace: the four sibling branches linked in the global task index. Docker Desktop Engine 29.4.3, Compose v5.1.4, PostgreSQL 17, Python 3.13 and Node 24 containers.

## Live synchronization

| Run | Requested dates | Provider requests | Received | New revisions | Confirmed total | Outstanding |
|---|---:|---:|---:|---:|---:|---:|
| Bootstrap 1 | 1448 | 29 | 1448 | 1448 | 1448 | 0 |
| Unchanged 2 | 0 | 0 | 0 | 0 | 1448 | 0 |
| Upgraded stack 3 | 0 | 0 | 0 | 0 | 1448 | 0 |
| Stop/restart 4 | 0 | 0 | 0 | 0 | 1448 | 0 |

Powerball Main history from 2015-10-07 to 2026-12-19. Source NY Open Data dataset d6yy-54nr. All due scheduled draws confirmed. No rejected observations, failures or pending retries. Live database contains 1,448 drawing rows, revisions and durable result events. Provider source attempts total 29.

Source requests are persisted in the local PostgreSQL database. Reproduce aggregate evidence without exporting drawing values.

```bash
make start
make sync
make stop
make start
# From lottery-infra, inspect persistent audit counters.
docker compose -p lottery-live --env-file .env.live exec -T db psql -U lottery -d lottery -c "SELECT id,status,counters FROM import_runs ORDER BY id;"
docker compose -p lottery-live --env-file .env.live exec -T db psql -U lottery -d lottery -c "SELECT run_id,count(*) FROM source_attempts GROUP BY run_id ORDER BY run_id;"
```

Source attempt rows also record the exact date arrays, timestamps, outcome, HTTP status and duration. Raw live drawing records stay in the local database.

## Isolated fixture repair

`make test-integration` ran with a newly generated project and independent PostgreSQL volume.

| Run | Due | Requested | Provider calls | Inserted | Confirmed | Missing |
|---|---:|---:|---:|---:|---:|---:|
| Gap bootstrap | 3 | 3 | 1 | 2 | 2 | 1 |
| Retry deferred | 3 | 0 | 0 | 0 | 2 | 1 |
| Repair plus new date | 4 | 2 | 1 | 2 | 4 | 0 |
| Unchanged | 4 | 0 | 0 | 0 | 4 | 0 |

Actual requested repair dates: `{2026-12-14,2026-12-19}`. The query returned only these two unresolved dates. Database drawing/revision/event counts: `4|4|4`. Restart preserved four revisions. The fixture project and its volumes were removed after acceptance. The persistent live volume was preserved.

## Checks and results

| Command | Observed result |
|---|---|
| `make -C lottery-api check` | Ruff passed, 15 PostgreSQL/HTTP/job tests passed, 89% application coverage. Migration upgrade, downgrade and re-upgrade passed in disposable DB. |
| `make -C lottery-analysis check` | Ruff passed, 7 tests passed. |
| `make -C lottery-web check` | TypeScript and Vite build passed, 2 component tests passed. |
| `make docs-check` in all four repositories | Task state, links, requirements and Mermaid syntax passed. |
| `make check-contracts` | Public and private OpenAPI copies and generated TypeScript client byte-identical. |
| `make config-check` | Compose validation passed. |
| `make test-integration` | Fixture bootstrap, deferred retry, exact repair, zero-call repeat, DB restart, health checks and Playwright passed. |
| `make test-live` | Playwright passed on live data. Both pools displayed all 95 values, counts summed to 5N and N, keyboard table expansion, single-date filter, 390px responsive check and private route denial passed. |

Contract SHA256 public `0c0d46555f1002f9323f87827f17e040082b2d51aa13701e8f79939e7a72f5b2`, worker `e67a5cbe90a5bd2bcb13dbc12b1c19297c0f643d647924305568d5a9e5a6373d`.

The first browser assertion requested a different date range from the dashboard and encountered a legitimate pending calculation. The assertion was corrected to request the dashboard's exact range. Both modes passed subsequent complete reruns. A Starlette/AnyIO deprecation warning remains during API tests.

Synthetic screen evidence lives in the web LOT-014 task record. Live service remains running at http://localhost:8080. No M2–M5 implementation, merge or provisioning performed. Cross-repository CI access is deferred; local integration passed without additional repository credentials.

Separate `make start-fixture` and `make sync-fixture` also passed with three synthetic draws, one first-run adapter request and zero on the unchanged run. `make stop-fixture` preserved that isolated fixture volume. See [review order and implementation SHAs](review-order.md).

## Final post-merge live recheck

December 21, 2026 Eastern Time: `make test-live` passed (1 Playwright test). API coverage remained 1,448 confirmed of 1,448 due, latest confirmed December 19, zero outstanding dates and zero last-run provider requests. The live stack remains available at http://localhost:8080. All M1 implementation PR merges were verified on GitHub.
