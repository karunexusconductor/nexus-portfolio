# SPDX-License-Identifier: MIT
"""Local evidence workflow with fixed, read-only stages and synthetic inputs."""
import argparse
from dataclasses import asdict, dataclass
from hashlib import sha256
import json
from typing import Callable, Literal


@dataclass(frozen=True)
class Evidence:
    record_id: str
    status: Literal["available", "unavailable"]


@dataclass(frozen=True)
class Result:
    status: Literal["agreed", "needs_review"]
    reason: str
    evidence_digests: tuple[tuple[str, str], ...]


Reader = Callable[[str], Evidence]


def review(record_id: str, first: Reader, second: Reader) -> Result:
    observed = []
    references = []
    for name, read in (("source_a", first), ("source_b", second)):
        try:
            item = read(record_id)
        except OSError:
            return Result("needs_review", f"{name} unavailable", tuple(references))
        if item.record_id != record_id or item.status not in ("available", "unavailable"):
            return Result("needs_review", f"{name} returned invalid evidence", tuple(references))
        encoded = json.dumps(asdict(item), sort_keys=True, separators=(",", ":")).encode()
        references.append((name, sha256(encoded).hexdigest()))
        observed.append(item)
    if observed[0] != observed[1]:
        return Result("needs_review", "sources disagree", tuple(references))
    return Result("agreed", "both sources returned the same status", tuple(references))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--disagree", action="store_true")
    args = parser.parse_args()

    def source_a(record_id: str) -> Evidence:
        return Evidence(record_id, "available")

    def source_b(record_id: str) -> Evidence:
        return Evidence(record_id, "unavailable" if args.disagree else "available")

    print(json.dumps(asdict(review("synthetic-001", source_a, source_b)), indent=2))
