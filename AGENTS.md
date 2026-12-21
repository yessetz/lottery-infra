# Lottery infra repository instructions

Owner: yessetz/lottery-infra. Cross-repository governance, Compose, integration and deployment.

<!-- COMMON POLICY START -->
### Ownership and Git authority

| Personal repository | Owned components |
|---|---|
| yessetz/lottery-infra | Cross-repository roadmap and index, Compose, local startup, integration suite, architecture, later OpenTofu and deployment |
| yessetz/lottery-api | FastAPI, Python, SQLAlchemy, Alembic, PostgreSQL, source adapters, jobs, OpenAPI, forecasts and evaluation persistence |
| yessetz/lottery-analysis | Python worker, game-aware feature builders, model registry, probability estimates, scoring and replay |
| yessetz/lottery-web | React, Vite, TypeScript, generated client, accessible heat maps and experiment views |

- Use the four existing sibling clones. No parent Git repository. Preserve unrelated files and local work. Verify each origin belongs to yessetz and confirm the authenticated identity before writes. Never print tokens, change global credentials or switch to an organization account. Check remote refs explicitly. A missing local upstream does not prove an empty remote.
- When a remote is confirmed empty, the sole direct default-branch exception is one empty initialization commit on main, pushed normally to establish a PR base. Recheck for races. If policy prevents this, record the blocker. If the remote has history, use its existing default branch. Never overwrite remote history.
- For assigned work, create or reuse task branches like feat/LOT-010-sync-history, fix/LOT-011-gap-retry or docs/LOT-001-governance. One task branch and PR per affected repository, no unrelated changes. Use explicit file staging, review the diff, scan for secrets and commit with the ID, for example feat(sync): LOT-010 import missing draws. Push only scoped branches, open or update PRs and inspect CI. No repeated approval needed for these actions within the assigned task.
- Use draft PRs for incomplete or dependent work. For stacked tasks branch from the dependency and target its branch, identifying the eventual default base. Retarget after the dependency merges. Link related PRs and specify merge order. A PR includes why, scope, linked task, diagrams, test evidence, screenshots for UI, migration and rollback, risks and acceptance checklist. Mark ready only when applicable checks pass.
- No self-merge, force push, destructive reset, branch deletion, protection changes, new repositories, paid resources or deployments without a separate request. Do not fabricate signatures, PR URLs or test results. If remote operations fail, continue with safe local work and record what remains. Give exact recovery commands using the actual branch and repository.
- Put common policy in every repository so it works independently. Keep a versioned master in lottery-infra/docs/governance and check for drift. Never commit credentials, raw datasets, DB files, real environment files or third-party API keys.

### Task documentation and diagrams

Every repository owns docs/tasks/{actual,blocked,canceled,done}/ and docs/tasks/README.md. Use one directory per task such as docs/tasks/actual/LOT-010-sync-history/. Reserve global IDs in lottery-infra/docs/tasks/README.md. For multi-repository tasks reuse the ID and provide a scoped record in each affected repo. The index links records, owners and PRs. Create only the relevant records. Use a stable ID lookup to avoid broken links after moves.

| Folder | Meaning and required evidence |
|---|---|
| actual | Planned, active or awaiting review. Record substatus and next action. |
| blocked | Record dependency, failure evidence, attempts, owner, unblock condition and recheck step. |
| canceled | Preserve reason, decision date, impact, cleanup and replacement ID if any. |
| done | Acceptance satisfied, required checks passed and implementation merged. Record merged SHA and date in the next documentation PR. |

Move the same folder with git mv and update indexes and status history. Never copy a task into multiple states in one repository. Use a follow-up documentation branch for merged-task closeout, grouped by milestone. Administrative status-only changes use the existing task ID and do not recursively create new tasks.

Each task includes README.md, diagrams/ and evidence/ as needed. Use this record template.

```markdown
# LOT-000 • Short title
- State, substatus, owner, repositories, priority, milestone
- Created and updated UTC, status history, decision dates
- User need, intended outcome, scope and explicit exclusions
- Dependencies, assumptions, risks, decisions and alternatives
- Branches, commits, PRs and merge order
- Numbered requirements and measurable acceptance criteria
- Implementation steps with file paths and diagram node IDs
- API, schema, migrations, data lineage and compatibility
- Test plan, exact commands, actual results, skipped tests and CI links
- Security, observability, rollback and recovery
- Blocker or cancellation details when applicable
- Remaining work and closeout evidence

| Requirement | Step | Diagram/node | Source path | Test ID | Evidence | Status |
|---|---|---|---|---|---|---|
```

All features, analysis methods, models and operational steps must appear in version-controlled Mermaid diagrams. A diagram can cover several steps if every step maps to a named node. Include inputs, decisions, outputs, failures and retries. Use ER diagrams for schema, sequence diagrams for APIs, state diagrams for lifecycles and flowcharts for analytical pipelines. Keep editable source beside the record or link to a canonical shared diagram. Validate Mermaid syntax, links, state uniqueness and traceability in CI. Update diagrams in the same PR as behavior changes.

### Delivery roadmap

| Milestone | Seed tasks | Exit condition |
|---|---|---|
| M0 | LOT-001 governance, LOT-002 scaffolds and CI, LOT-003 Compose | Four runnable components, persistent PostgreSQL, health checks, local runbook and automated checks |
| M1 | LOT-010 rules and schema, LOT-011 history sync, LOT-012 draws API, LOT-013 frequency analysis, LOT-014 dashboard, LOT-015 integration | One command starts the stack, imports once, repairs gaps and shows real Powerball history with both pools |
| M2 | LOT-020 forecast ledger, LOT-021 scoring, LOT-022 live result reconciliation | A dated prediction is locked, scored, audited and displayed without manual edits |
| M3 | LOT-030 replay, LOT-031 baseline models, LOT-032 comparisons | Reproducible walk-forward experiments and comparison against uniform odds |
| M4 | LOT-040 advanced heat maps, LOT-041 experimental models | Each visualization and model has documentation, diagrams, tests and measured results |
| M5 | LOT-050 AWS cost and security review, LOT-051 deployment | Separate approval before provisioning. GitHub OIDC, pinned images, backups, restore test, private access and rollback |

### M0 and M1 implementation contract

Run Compose from lottery-infra with sibling build contexts. Bind only the local web entry point to localhost, proxy /api and keep DB and worker private. Use pinned dependencies, named volumes, migrations, health checks, a one-shot sync job and a clear README. Provide one startup command, an explicit sync command and an offline fixture mode. Restarting the stack must preserve the volume. Keep synthetic data separate from real data.

The API owns a versioned OpenAPI schema and worker contract. Generate the client and run compatibility checks. Start with GET /api/v1/games and GET /api/v1/games/{game}/draws, /heatmaps and /sync-status under the same game prefix. Support bounded date filters, pagination, source freshness and status. The worker uses private authenticated job claims with leases, idempotency and bounded retries. Keep database writes in the API.

Use games, effective-dated rule_versions, expected_draws, draw_revisions, import_runs and jobs. Enforce a unique game, local draw date and session, with a separate revision identity. Main and Double Play must not mix. Use America/New_York for the scheduled date and UTC for event timestamps. Preserve original scheduled date for postponed draws. Track scheduled, awaiting_result, postponed, confirmed and canceled independently from fetch failures. Store winning values, multiplier when known, source, retrieval time, publication time if known and checksum. Validate five distinct white numbers 1–69 and one independent red 1–26. A white and red value may coincide.

Start Powerball on 2015-10-07. Schedule Wednesday and Saturday, adding Monday on 2021-08-23. Handle official exceptions explicitly. Keep draws before this rule version separate. Configure pools and calendars per game so Mega Millions can be added later without mixing model histories.

### Import once, then fill only new and missing dates

Prefer [New York Open Data](https://data.ny.gov/Government-Finance/Lottery-Powerball-Winning-Numbers-Beginning-2010/d6yy-54nr) dataset d6yy-54nr. Check the current schema and query capabilities before implementing. Use API Ninjas only if configured and entitled. The previous SQLite snapshot is optional, with 1,447 current-format main draws through 2026-12-16. Treat it as a dated comparison fixture, never as a fixed current row count. If provided, validate and seed it once, then request only uncovered dates. Otherwise bootstrap from one source. No automatic second full-source download.

```mermaid
flowchart TD
  A["Acquire game lock"] --> B["Build due date set"]
  B --> C["Subtract confirmed and canceled draws"]
  C --> D{"Eligible gaps?"}
  D -->|No| E["Log zero source calls"]
  D -->|Yes| F["Fetch only missing dates"]
  F --> G{"Valid result?"}
  G -->|Yes| H["Commit revision and result event"]
  G -->|Pending| I["Schedule retry with backoff"]
  G -->|Conflict| J["Quarantine for review"]
  H --> K["Record coverage and release lock"]
  E --> K
  I --> K
  J --> K
```

- On startup or explicit sync, compute eligible dates locally. Exclude future or not-yet-due draws and respect retry times. A maximum date alone misses historical gaps. Compute a set difference over the entire eligible schedule.
- Persist bootstrap progress, use bounded pages and transactions, and resume interrupted imports from unresolved dates. Use exact-date filters or contiguous missing ranges, excluding completed dates. With no gaps, issue zero draw-provider requests. Do not fetch data on page views, model runs or backtests.
- Use a per-game lock, database uniqueness, retry with jitter and rate-limit handling. Log requested, received, inserted, missing, rejected, deferred and failed counts. Distinguish provider failure from an absent result. Preserve confirmed records on malformed responses. Report partial coverage.
- A separate explicit correction command may recheck a named confirmed date. Append an audited revision and rescore affected evaluations without changing frozen predictions. No routine rescans. Persist a result event transactionally in M1. Add the idempotent scoring consumer in M2 so a crash cannot lose a scoring event.
- Display last successful sync, latest confirmed drawing, outstanding missing dates and stale status. Heat maps use confirmed draws only, include zero-count values, show sample size and separate observed frequency from fair probability. Show a table alternative, loading, empty and error states.

### M2 prediction records and scoring

Store experiments, model_versions, forecasts, forecast_tickets and evaluations. Save game, draw ID and local target date, game status by relation, mode, UTC cutoff and creation time, model version, Git SHA, configuration, seed, training snapshot hash, input date range, predicted numbers, per-number probabilities when available and ticket count. Preserve manual inputs alongside generated ones. Use immutable forecast versions. Reject late live entries. Keep forecast status distinct from draw status. Until confirmed, match scores are null. Void canceled games. A unique ticket and result revision pair prevents double scoring.

```mermaid
flowchart TD
  A["Manual or model input"] --> B["Validate and freeze forecast"]
  B --> C{"Target status"}
  C -->|Pending or postponed| D["Keep score empty"]
  D --> C
  C -->|Canceled| E["Void forecast"]
  C -->|Confirmed| F["Match white set and red separately"]
  F --> G["Save evaluation by result revision"]
  G --> H["Display score and model history"]
```

Use unordered white set intersection. Match the red only against red. Display white hits out of five, red hit as a boolean, and overall match percentage = 100 × (white hits + red hit) / 6. Store integer hits, calculate at full precision and round only for display. Exclude Power Play. This is descriptive overlap, not a win probability or prize tier.

Example with synthetic values. Predicted whites 4, 12, 24, 42, 61 and red 9. Actual whites 4, 12, 31, 42, 66 and red 9. Record 3/5 white, 1/1 red, 4/6 overall and 66.67%. Show every ticket and mean per equal budget. Never rank a multi-ticket model by its best ticket alone.

### M3 and M4 research rules

- For each historical target T, use only draws strictly before T and revisions available by the cutoff where known. Hide targets from the worker, freeze the prediction, then evaluate. Mark date-only historical reconstructions separately from actual live forecasts. Fit transforms and tune only on earlier windows. Use chronological validation and preserve a final untouched evaluation period.
- Start with uniform probabilities, seeded random tickets and frequency shrunk toward uniform. For either pool let p = (hits + 100 × fair probability) / (eligible draws + 100). Test 30, 100 and 300-draw windows. Compare exponential decay and regularized gap models later. Each model needs a model card with hypothesis, formula, training data, parameters, diagram, limitations, tests and results including failures.
- Separate probability accuracy from ticket overlap. Report per-pool mean Brier score across eligible numbers, skill = 1 − model Brier / uniform Brier, paired dates, uncertainty, white match distribution and red hit rate. White inclusion probabilities sum to five and red to one. Compare equal budgets and identical targets. Use the 2024 calendar year as an initial replay smoke test. Preserve every run and show improvement or deterioration over time.
- Add sorted-position, temporal, pair, recurrence and expected-deviation heat maps. Compare sorted positions to the correct order statistic. No assumption that past frequency improves fair-draw odds.

### Required testing and acceptance

Every behavior change includes automated tests and an updated traceability row. Require passing relevant checks before marking ready. Enforce coverage of changed business logic and explicitly test edge paths. No live network dependency in CI. Keep an optional provider smoke test separate.

| Scope | Minimum evidence |
|---|---|
| API and DB | Real PostgreSQL migration from empty, constraints, rollback or recovery, API contract, pagination, validation, game isolation and concurrent sync |
| Sync | Empty bootstrap, unchanged second run with zero provider calls, one old hole and one new due date requesting exactly those two, delayed publication, interrupted resume, rate limit, invalid payload, duplicate and audited correction |
| Analysis | Hand-calculated fixtures, zero counts, boundary dates, denominator, sorted positions and red/white independence |
| Models | Fixed seeds, valid probabilities, reproducibility, no target leakage, future-data mutation test, insufficient history, equal budgets and uniform benchmark |
| Forecasts | All 12 white-hit and red-hit combinations, unordered whites, same value in both pools, null pending, cancellation, late live rejection and revision-based rescoring |
| Web | Unit and component tests, keyboard access, responsive layouts, filters, empty/error states, and browser end-to-end flow from stored data to heat map |
| Infrastructure | Compose validation, cold start, restart persistence, health checks, clean test teardown without touching user volumes, documentation and diagram validation |

M1 acceptance requires proof from a running local stack. If live history is inaccessible, complete fixture-based work and explicitly keep live import verification blocked. Never substitute synthetic results for real history or declare unrun checks passed.
<!-- COMMON POLICY END -->
