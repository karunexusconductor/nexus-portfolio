# Architecture

```mermaid
flowchart LR
    R[Record ID] --> C[Workflow coordinator]
    C --> A[Source A adapter]
    C --> B[Source B adapter]
    A --> V[Validate and compare]
    B --> V
    V -->|Agreement| S[Agreed result with digests]
    V -->|Disagreement, mismatch or missing evidence| H[Needs review]
```

The coordinator knows the requested record and two fixed reader interfaces. Each reader returns the same small record type. The coordinator checks identity, compares the observed values and retains a SHA-256 digest of the canonical evidence from each accepted reader. An unavailable source stops the workflow and preserves any evidence already collected.

Digests make the same fixture reproducible. They do not authenticate a source or prove that two live sources are independent. The sample does not interpret a missing observation as a negative result. A human can investigate `needs_review` without an automatic write or remedial action.
