"""Certify a lower bound on the number of members of sizes three through six."""
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "rank-entropy"))
import interval as rank


def verify(data):
    lo, hi, entropy, grams, denominator, multipliers = data
    assert 126 <= lo < hi <= 32768 and denominator > 0
    rows = rank.make(lo, hi, entropy, grams, compressed=True)

    # P and Q count residual and marked members respectively.
    small = {(kind, a): -1 for kind in ("P", "Q") for a in range(3, 6)}
    rows.append((small, -30))
    # A family of L+17 <= 230 members has disjoint triples. Pulaj gives
    # the bound of seven on fifteen points for every remaining size.
    rows.append(({("P", 3): 1, ("Q", 3): 1}, 5 if hi <= 213 else 7))

    total = defaultdict(int)
    rhs = 0
    for index, weight in multipliers:
        assert 0 <= index < len(rows) and weight > 0
        row, b = rows[index]
        rhs += weight * b
        for variable, coefficient in row.items():
            total[variable] += weight * coefficient
    for a in range(3, 7):
        total[rank.P(a)] += denominator
        total[rank.Q(a)] += denominator

    # Every variable is between zero and hi+15; the auxiliary y equals zero.
    negative = sum(min(0, c) for v, c in total.items() if v != "y")
    return Fraction((hi + 15) * negative - rhs, denominator)


if __name__ == "__main__":
    certificates = json.loads((HERE / "duals.json").read_text())
    assert rank.integers(certificates)
    end = 126
    for data in certificates:
        lo, hi = data[:2]
        assert lo == end
        score = verify(data)
        assert score > 54
        print(lo, hi, "lower bound in millionths", score * 10**6 // 1)
        end = hi
    assert end == 32768
    print("All intervals passed, count >= 55.")
