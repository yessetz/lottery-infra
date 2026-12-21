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
