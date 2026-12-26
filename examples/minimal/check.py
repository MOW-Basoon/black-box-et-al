# SPDX-License-Identifier: Apache-2.0
"""Check a synthetic citation list against a separate similarity ranking."""

import json
from pathlib import Path


def compare(references: set[str], complete: bool, scores: dict[str, float]):
    """For the closed toy universe, keep unobserved links distinct from absences."""
    if not scores or not references <= scores.keys():
        raise ValueError("Provide a score for every candidate, including every reference.")
    if type(complete) is not bool:
        raise TypeError("List completeness must be explicit.")
    if not all(type(x) in (int, float) and -1 <= x <= 1 for x in scores.values()):
        raise ValueError("Expected cosine scores in [-1, 1].")
    peak = max(scores.values())
    # A tie is a set of co-leaders, independent of input order.
    nearest = sorted(p for p, score in scores.items() if score == peak)
    links = {p: "cited" if p in references else "absent" if complete else "unknown"
             for p in sorted(scores)}
    return {"nearest": nearest, "links_from_A": links}


def check():
    inputs = json.loads(Path(__file__).with_name("input.json").read_text(encoding="utf-8"))
    cases = [
        (inputs["complete"], {"nearest": ["C"], "links_from_A": {"B": "cited", "C": "absent"}}),
        (inputs["partial"], {"nearest": ["C"], "links_from_A": {"B": "cited", "C": "unknown"}}),
    ]
    for row, expected in cases:
        result = compare(set(row["observed"]), row["complete"], inputs["similarity_to_A"])
        if result != expected:
            raise AssertionError((result, expected))
        print(json.dumps(result, sort_keys=True))
    tied = compare(set(), False, {"C": 0.4, "B": 0.4})
    if tied != {"nearest": ["B", "C"], "links_from_A": {"B": "unknown", "C": "unknown"}}:
        raise AssertionError(tied)
    for invalid in ({}, {"B": 1.5}, {"C": 0.5}):
        try:
            compare({"B"}, True, invalid)
        except ValueError:
            continue
        raise AssertionError(invalid)


if __name__ == "__main__":
    check()
