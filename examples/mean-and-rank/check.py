# SPDX-License-Identifier: Apache-2.0
"""Two synthetic counterexamples. Python 3.10+, standard library only."""

from fractions import Fraction as F
from itertools import permutations
from math import isclose, log1p
from statistics import mean
from unittest import TestCase, main


def first(scores):
    """Keep every tied leader. Never resolve a tie by input order."""
    best = max(scores.values())
    return {name for name, value in scores.items() if value == best}


def gap(observed, counts, selected):
    """Use the actual size of the selected set, including all tied leaders."""
    total = sum(counts[name] for name in selected)
    return observed - F(total, len(selected))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def exchange_scores():
    """Enumerate a two-coordinate frequency class, including the identity."""
    candidates = {
        "X": (1, 0, 0),
        "Y": (0, 1, 0),
        "Z": (F(2, 3), F(2, 3), F(1, 3)),
    }
    columns = zip(*candidates.values(), strict=True)
    frequencies = tuple(sum(x != 0 for x in column) for column in columns)
    if frequencies != (2, 2, 1) or any(dot(v, v) != 1 for v in candidates.values()):
        raise ValueError("The example requires the stated frequencies and unit vectors.")
    for x, y in permutations((1, 0)):
        query = (x, y, 0)
        yield {name: dot(query, v) for name, v in candidates.items()}


class MeanAndRank(TestCase):
    def test_equal_errors_different_neighbors(self):
        counts = {"X": 0, "Y": 1, "Z": 5}
        observed = 2
        scores = (F(9, 10), F(1, 2), F(1, 10))
        estimates, gaps = [], []
        for row, expected in [(scores, "X"), (scores[::-1], "Z")]:
            similarities = dict(zip(counts, row, strict=True))
            self.assertEqual(first(similarities), {expected})
            self.assertEqual(mean(row), F(1, 2))
            estimates.append(2 * mean(row))
            gaps.append(gap(observed, counts, first(similarities)))
        self.assertEqual(estimates, [1, 1])
        self.assertEqual(gaps, [2, -3])
        errors = [abs(log1p(observed) - estimate) for estimate in estimates]
        self.assertEqual(errors[0], errors[1])
        self.assertTrue(isclose(errors[0], 0.0986122886681098, abs_tol=1e-14))

        # In the first row both log estimates fall below the observation,
        # but they move in opposite directions from the same baseline.
        baseline = mean(log1p(y) for y in counts.values())
        self.assertLess(log1p(counts["X"]), baseline)
        self.assertLess(baseline, estimates[0])
        self.assertLess(estimates[0], log1p(observed))

    def test_rank_after_averaging(self):
        rows = list(exchange_scores())
        self.assertEqual(len(rows), 2)
        self.assertEqual([first(s) for s in rows], [{"X"}, {"Y"}])
        expected = {j: mean(row[j] for row in rows) for j in rows[0]}
        self.assertEqual(expected, {"X": F(1, 2), "Y": F(1, 2), "Z": F(2, 3)})
        self.assertEqual(first(expected), {"Z"})
        shares = {
            j: F(sum(j in first(row) for row in rows), len(rows))
            for j in rows[0]
        }
        self.assertEqual(shares, {"X": F(1, 2), "Y": F(1, 2), "Z": 0})

    def test_ties(self):
        leaders = first({"X": 1, "Y": 0, "Z": 1})
        self.assertEqual(leaders, {"X", "Z"})
        self.assertEqual(gap(2, {"X": 0, "Y": 1, "Z": 5}, leaders), F(-1, 2))


if __name__ == "__main__":
    main(verbosity=2)
