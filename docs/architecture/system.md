# System architecture

```mermaid
flowchart LR
  U[Browser] --> W[React web proxy]
  W --> A[FastAPI]
  A --> DB[(PostgreSQL)]
  S[API sync] --> P[NY Open Data]
  S --> DB
  J[Analysis worker] -->|Private jobs| A
  DB --> E[Result events]
  E --> A
```

See the task records for implementation-specific diagrams and tests.
