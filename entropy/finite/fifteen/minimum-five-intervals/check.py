"""Check integer certificates for the fifteen-point minimum-five branch."""
from collections import defaultdict
from fractions import Fraction
import gzip
import json
from math import comb
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "rank-entropy"))
import interval as rank

FIVE_SET_BOUND = 53
MAX_NORMALIZED_SIZE = 5815


def rank_count(sizes, coefficient=1):
    return {var(a): coefficient for var in (rank.P, rank.Q) for a in sizes}


def rows_for(lo, hi, entropy, grams):
    rows = rank.make(lo, hi, entropy, grams, compressed=True)
    rows.extend([
        (rank_count(range(3, 6), -1), -30),
        (rank_count(range(3, 7), -1), -55),
        (rank_count([5]), 991),
        (rank_count([3, 4]), 0),
    ])
    # Two residual edges survive in each direction. All pair counts and
    # marked S counts have been divided by L, with S(15) equal to 1/L.
    edges = {rank.Y(a, a+1, a+1): -1 for a in range(3, 13)}
    edges[rank.S(15)] = 30
    rows.append((edges, 0))
    caps = {5: {5: 1, 6: 6, 7: 13}, 6: {6: 1, 7: 7, 8: 25}}
    for b, table in caps.items():
        for r in range(max(table) + 1, 16):
            table[r] = r * table[r-1] // (r-b)
    for a in rank.A:
        for b, table in caps.items():
            if b <= a:
                inside = defaultdict(int)
                inside[rank.Y(a, b, a)] += 1
                inside[rank.W(a, b, a)] += 1
                inside[rank.f(a)] -= table[a]
                rows.append((inside, 0))
            for u in rank.rank(a, b):
                j = a + b - u
                bound = table[u] * comb(b, j)
                if a in caps:
                    bound = min(bound, caps[a][u] * min(table[u], comb(a, j)))
                pairs = defaultdict(int)
                pairs[rank.Y(a, b, u)] += 1
                pairs[rank.S(u)] -= bound
                if u in rank.A:
                    pairs[rank.f(u)] -= bound
                rows.append((pairs, 0))
    for a in rank.A:
        capacity = 1 + sum(caps[b][a] if b in caps else comb(a, b)
                           for b in range(5, a+1))
        # A largest member omitting a point contains more than half of the
        # family as subsets, and the normalized family has m=L+17 members.
        if capacity < (lo + 18)//2:
            rows.append(({rank.Q(a): 1}, 0))
    return rows


def lower_bound(goal, certificate):
    assert rank.integers(certificate)
    lo, hi, entropy, grams, denominator, prices = certificate
    assert 1 <= lo < hi <= 32768 and denominator > 0
    rows = rows_for(lo, hi, entropy, grams)
    total = defaultdict(int)
    rhs = 0
    for index, weight in prices:
        assert 0 <= index < len(rows) and weight > 0
        row, bound = rows[index]
        rhs += weight * bound
        for variable, coefficient in row.items():
            total[variable] += weight * coefficient
    if goal == "fives":
        total[rank.P(5)] += denominator
        total[rank.Q(5)] += denominator
    elif goal == "minus_L":
        for a in rank.A:
            total[rank.P(a)] -= denominator
    else:
        assert goal == "zero"
    negative = sum(min(0, c) for v, c in total.items() if v != "y")
    return Fraction((hi+15)*negative-rhs, denominator)


def check():
    with gzip.open(HERE / "duals.json.gz", "rt") as stream:
        certificates = json.load(stream)
    allowed = set(range(130, 32769, 2))
    fives = {}
    for goal, data in certificates:
        lo, hi = data[:2]
        bound = lower_bound(goal, data)
        if goal == "zero":
            assert bound > 0
            allowed.difference_update(range(lo, hi+1))
        elif goal == "minus_L":
            allowed.difference_update(L for L in range(lo, hi+1) if -L < bound)
        else:
            for L in range(lo, hi+1):
                fives[L] = max(fives.get(L, 0), -(-bound.numerator//bound.denominator))
        print(f"{lo:5} {hi:5} {goal:8}  lower bound in millionths {bound*10**6//1}")
    assert allowed and all(L in fives for L in allowed)
    minimum_count = min(fives[L] for L in allowed)
    upper_size = max(allowed) + 17
    assert minimum_count >= FIVE_SET_BOUND
    assert upper_size <= MAX_NORMALIZED_SIZE
    print(f"At least {minimum_count} five-sets. Normalized family size at most {upper_size}.")


if __name__ == "__main__":
    check()
