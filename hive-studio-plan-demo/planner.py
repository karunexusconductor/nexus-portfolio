# SPDX-License-Identifier: MIT
"""Validate and apply an approved timeline proposal using synthetic clips."""
import argparse
from dataclasses import dataclass, replace
import json
from pathlib import Path


@dataclass(frozen=True)
class Timeline:
    revision: int
    clips: tuple[str, ...]


@dataclass(frozen=True)
class Proposal:
    revision: int
    clips: tuple[str, ...]


def parse_plan(text: str, timeline: Timeline, library: frozenset[str]) -> Proposal:
    data = json.loads(text)
    if not isinstance(data, dict) or set(data) != {"revision", "append"}:
        raise ValueError("Expected revision and append fields")
    if type(data["revision"]) is not int or data["revision"] != timeline.revision:
        raise ValueError("Proposal must target the current timeline revision")
    clips = data["append"]
    if not isinstance(clips, list) or not 1 <= len(clips) <= 5:
        raise ValueError("Append must contain one to five clip IDs")
    if any(not isinstance(clip, str) or clip not in library for clip in clips):
        raise ValueError("Every clip ID must come from the local library")
    return Proposal(timeline.revision, tuple(clips))


def apply_plan(timeline: Timeline, proposal: Proposal, *, approved: bool) -> Timeline:
    if approved is not True:
        raise ValueError("Explicit approval required")
    if proposal.revision != timeline.revision:
        raise ValueError("Stale proposal. Review again against the current timeline.")
    return replace(timeline, revision=timeline.revision + 1, clips=timeline.clips + proposal.clips)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("proposal", type=Path)
    parser.add_argument("--approve", action="store_true")
    args = parser.parse_args()
    current = Timeline(1, ("intro",))
    proposed = parse_plan(args.proposal.read_text(encoding="utf-8"), current, frozenset({"title", "outro"}))
    if args.approve:
        current = apply_plan(current, proposed, approved=True)
        print(json.dumps({"revision": current.revision, "clips": current.clips}))
    else:
        print(json.dumps({"status": "needs_review", "append": proposed.clips}))
