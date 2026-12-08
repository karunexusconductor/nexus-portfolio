# Architecture

```mermaid
flowchart LR
    P[Structured plan fixture] --> V[Validate operation, clip IDs and revision]
    V --> R[Human review]
    R -->|Approved| A[Recheck revision and apply]
    A --> T[New immutable timeline value]
```

The planner accepts an allowlisted append operation and IDs present in the local library. It binds the plan to the current timeline revision. Applying the plan needs an explicit approval flag. An intervening revision change invalidates the approved proposal and requires a fresh review.

The demonstration drives the workflow with a JSON fixture. A future model or UI could supply proposals through the same validation interface. The parser does not run commands, open named media or interpret prose. The sample approval flag models intent within one process. Identity, durable approvals and concurrent writes require separate controls in a real application.
