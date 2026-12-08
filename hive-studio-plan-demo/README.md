# Hive Studio plan demo

A small sample inspired by Hive Hub Studios, a local image and video editing prototype with a proposal-and-review workflow. This demo shows how an integration can turn structured planning output into a narrowly scoped, human-approved timeline update.

## Run locally

Requires Python 3.11 or newer. The example uses synthetic clip IDs and has no dependencies.

```sh
python3 planner.py example-plan.json
python3 planner.py example-plan.json --approve
python3 -m unittest -v
```

The first command displays `needs_review` without applying the proposal. The second applies it to an in-memory fixture and prints revision 2 with the appended clips. Each command starts from a fresh fixture. Change the proposal revision or use an unknown clip ID to see validation fail.

## Maturity

Runnable workflow excerpt. It demonstrates validation, explicit approval and stale-proposal rejection. Model inference, a timeline UI, media processing and project persistence are outside this sample. See [architecture](ARCHITECTURE.md).
