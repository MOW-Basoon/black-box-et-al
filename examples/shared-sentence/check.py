"""Black Box et al. 04. Exact arithmetic on synthetic unit vectors."""
import csv
from fractions import Fraction as F
from itertools import product
from pathlib import Path

VECTORS = {"a": (1, 0), "b": (0, 1), "c": (F(3, 5), F(4, 5)), "d": (1, 0)}
HEADER = "case question data all_n all_mean off_n off_mean drop_n drop_mean".split()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def cosine(x, y):
    # The vectors are already normalized. Each key identifies a position.
    return sum(F(i) * j for i, j in zip(VECTORS[x], VECTORS[y], strict=True))


def score(question, data):
    for side in (question, data):
        require(side and len(side) == len(set(side)), "empty or repeated position")
        require(set(side) <= VECTORS.keys(), "unknown position")
    shared = set(question) & set(data)
    pairs = list(product(question, data))
    groups = {
        "all": pairs,
        "off": [(x, y) for x, y in pairs if x != y],
        "drop": [(x, y) for x, y in pairs if x not in shared and y not in shared],
    }
    result = {}
    for label, group in groups.items():
        n = len(group)
        mean = sum(cosine(x, y) for x, y in group) / n if n else None
        result[label] = n, mean
    n, all_mean = result["all"]
    m, off_mean = result["off"]
    require(n - m == len(shared), "unexpected diagonal size")
    if m:
        require(all_mean - off_mean == F(n - m, n) * (1 - off_mean), "identity")
    return result


def check():
    require(all(cosine(x, x) == 1 for x in VECTORS), "expected unit vectors")
    with Path(__file__).with_name("cases.tsv").open(encoding="utf-8", newline="") as f:
        table = csv.DictReader(f, delimiter="\t")
        require(table.fieldnames == HEADER, "wrong schema")
        rows = list(table)
    require([r["case"] for r in rows] == ["A", "B", "C"], "wrong cases")
    for r in rows:
        require(None not in r and all(r.values()), "invalid row")
        scores = score(r["question"].split(","), r["data"].split(","))
        show = []
        for key, (n, mean) in scores.items():
            value = "NA" if mean is None else str(mean)
            require((str(n), value) == (r[key + "_n"], r[key + "_mean"]), key)
            show.append(f"{key}={value} (n={n})")
        print(r["case"], *show)
    require(score(["a"], ["a"])["off"] == (0, None), "empty off")
    require(score(["a"], ["b"])["drop"] == (1, 0), "observed zero")


if __name__ == "__main__":
    check()
