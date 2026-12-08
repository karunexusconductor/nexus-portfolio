# Agent orchestration demo

A deterministic, read-only workflow that models two evidence collectors and a reviewer. The coordinator checks record identity and source agreement before returning a typed result with provenance digests.

## Run locally

Requires Python 3.11 or newer. Both collectors use synthetic in-process fixtures.

```sh
python3 workflow.py
python3 workflow.py --disagree
python3 -m unittest -v
```

The first run returns `agreed`. The second returns `needs_review` with both source references. The tests also cover incorrect record identity and an unavailable source.

## Maturity

Runnable orchestration example with two fixed adapters. It demonstrates evidence boundaries and explicit handoff on disagreement. It uses no model calls, remote dispatch or autonomous remediation. See [architecture](ARCHITECTURE.md).
