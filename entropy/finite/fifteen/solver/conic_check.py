"""Replay the five conic-assisted 151-member exclusions using integer arithmetic."""
from collections import Counter
import json

from conic_build import HERE, L, N, extension, rank, tagged_rows
from conic_orbits import marked_counts

PARTS = {
    "p162": (3, 2) + (1,) * 10,
    "star2": (2, 2) + (1,) * 11,
    "star1": (2,) + (1,) * 13,
}


def replay(label, prices):
    if label in PARTS:
        rows = dict(tagged_rows(24, 31, {}, marked_counts(PARTS[label])))
    else:
        q = {"q23": 23, "q32": 32}[label]
        rows = dict(tagged_rows(q, q, {4: q}))
        # The identification of the total and residual four-set counts.
        if rows["omission_capacity", 4] != ([(rank.S(4), 1)], 0):
            raise ValueError("missing S(4)=0 implication")

    coeffs = Counter()
    rhs = 0
    for tag, multiplier in prices:
        if type(multiplier) is not int or multiplier <= 0:
            raise ValueError("invalid price")
        tag = tuple(tag)
        terms, bound = (extension.inequality(N, {}, tag, L) if tag[0] in ("en", "gram")
                        else rows[tag])
        rhs += multiplier * bound
        for key, c in terms:
            coeffs[key] += multiplier * c
    sizes = {"y": L*L, "w": 16*L, "S": 16, "cube": L}
    minimum = dict.fromkeys(sizes, 0)
    for key, c in coeffs.items():
        group = "y" if isinstance(key[0], int) else key[0]
        minimum[group] = min(minimum[group], c)
    gap = sum(sizes[group] * c for group, c in minimum.items()) - rhs
    if gap <= 0:
        raise ValueError("nonpositive exact margin")
    return gap


if __name__ == "__main__":
    certs = json.loads((HERE / "conic-runs.json").read_text())["certificates"]
    if set(certs) != {"q23", "q32", *PARTS}:
        raise ValueError("incomplete branch list")
    for label, prices in certs.items():
        print(f"{label}: {len(prices)} positive prices, exact gap {replay(label, prices)}")
