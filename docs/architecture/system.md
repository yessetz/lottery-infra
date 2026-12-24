# System architecture

```mermaid
flowchart LR
  U[Browser] --> W[React web proxy]
  W --> A[FastAPI]
  A --> DB[(PostgreSQL)]
  T[15-minute scheduler] --> S[API sync]
  S --> P[NY Open Data]
  S --> DB
  J[Analysis worker] -->|Private jobs| A
  DB --> E[Result events]
  E --> A
  A -->|Durable scoring jobs| J
  A -->|Forecast ledger and evaluations| W
```

See the task records for implementation-specific diagrams and tests.

[Advanced history maps](heatmaps.md) use the existing API job and private analysis worker path.
