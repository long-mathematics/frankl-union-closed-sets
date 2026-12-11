"""Check the separate rank-six bound without a smaller-ground theorem."""
from collections import defaultdict
from fractions import Fraction
import gzip
import json
from pathlib import Path

import interval


ROOT = Path(__file__).resolve().parent


def score(lo, hi, denominator, multipliers, entropy, grams):
    rows = interval.make(lo, hi, entropy, grams, compressed=False)
    # The 21-member result and Pulaj's Corollary 11.
    rows.append(({(kind, a): -1 for kind in ("P", "Q") for a in range(3, 6)}, -21))
    rows.append(({("P", 3): 1, ("Q", 3): 1}, 7))
    total = defaultdict(Fraction)
    rhs = 0
    assert type(denominator) is int and denominator > 0
    for i, weight in multipliers:
        assert type(i) is int and 0 <= i < len(rows) and type(weight) is int and weight >= 0
        row, b = rows[i]
        rhs += b * weight
        for var, coeff in row.items():
            total[var] += weight * coeff
    for kind in ("P", "Q"):
        for a in range(3, 7):
            total[kind, a] += denominator
    error = (hi + 15) * sum(min(0, x) for var, x in total.items() if var != "y")
    return Fraction(error - rhs, denominator)


def main():
    seeds = {}
    files = sorted((ROOT / "intervals" / "separating").glob("*.json"),
                   key=lambda p: int(p.stem.split("-")[0]))
    for p in files:
        _, _, entropy, grams, *_ = json.loads(p.read_text())
        assert interval.integers(entropy) and interval.integers(grams)
        seeds[p.stem] = entropy, grams
    end = 1
    records = json.loads(gzip.decompress((ROOT / "separating-six.json.gz").read_bytes()))
    for seed, extended, lo, hi, denominator, multipliers in records:
        assert type(lo) is type(hi) is int and lo == end and lo < hi <= 32768
        assert type(extended) is bool
        entropy, grams = (list(block) for block in seeds[seed])
        if extended:
            for other_entropy, other_grams in seeds.values():
                for new, current in ((other_entropy, entropy), (other_grams, grams)):
                    for direction in new:
                        if direction not in current:
                            current.append(direction)
        bound = score(lo, hi, denominator, multipliers, entropy, grams)
        assert bound > 30
        print(lo, hi, "lower bound in millionths", bound * 10**6 // 1, flush=True)
        end = hi
    assert end == 32768
    print("All separating intervals passed, count >= 31.")


if __name__ == "__main__":
    main()
