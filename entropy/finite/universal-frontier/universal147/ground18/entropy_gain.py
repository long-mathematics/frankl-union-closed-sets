"""Verify the entropy gain from reserving one nonmaximal column for the first reveal."""

from functools import cache
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "rank-entropy"))
import verify as rank

PHI_NUM = 16180339
GAIN_NUM = 3819660
DEN = 10**7
DEGREE_NUM = 448
DEGREE_DEN = 100


@cache
def locked_base(n, L):
    """Lower bound for the old two entropy terms with one undeletable leaf, in LOG units."""
    q = (L + n - 1) // 2
    edge_max = [0] * (L + 1)
    for t in range(2, L + 1):
        edge_max[t] = max(
            edge_max[v] + edge_max[t - v] + v for v in range(1, t // 2 + 1)
        )
    impossible = 10**50

    @cache
    def cost(j, d):
        if d == 1:
            assert j >= 2
            return min((q - b) * rank.split(b, 2) for b in (2, min(q, j)))
        return min(
            (q - b) * ((d - 1) * rank.split(1, 1) + rank.split(b - d + 1, 1))
            for b in (d, min(q, j + d))
        )

    @cache
    def best(s, j, prev):
        if j >= q:
            return 0
        if s < 2 or L - j > 2**s:
            return impossible
        low = max((prev + 1) // 2, (3 * (n - s + 1) + 1) // 2 - j, 2 if j < 2 else 1)
        # Choose the least-edge free coordinate among s-1 choices.
        high = min(L - q, (L - j) // 2, edge_max[L - j] // (s - 1))
        return min(
            (cost(j, d) + best(s - 1, j + d, d) for d in range(low, high + 1)),
            default=impossible,
        )

    assert L - 2 >= q
    dp = best(n, 0, 2)
    assert 0 <= dp < impossible
    return (PHI_NUM * q * L * rank.logs(L)[0] + GAIN_NUM * dp) // DEN


@cache
def reserved_gain(n, m, low, high):
    """Compute the extra gain when a first coordinate of degree in [low, high] exists."""
    if m % 2 != 1 or not 15 <= n <= 21 or not (137 <= m <= 149 or (n, m) == (15, 153)):
        raise ValueError("Expected an odd normalized frontier case")
    L = m - n - 2
    k = (m - 1) // 2 - n
    q = L - k
    if not 2 <= low <= high <= k:
        raise ValueError("Invalid residual degree interval")
    assert DEGREE_NUM * DEN * rank.LOG < 4 * PHI_NUM * rank.logs(2)[0] * DEGREE_DEN

    def first(d):
        absent = (L - d) ** 2
        exact_lower = sum(c * rank.logs(L**2, c)[0] for c in [absent, L**2 - absent])
        base_upper = (
            PHI_NUM * q * sum(c * rank.logs(L, c)[1] for c in (d, L - d)) + DEN - 1
        ) // DEN
        already_counted = (
            DEGREE_NUM * (k - d) * rank.LOG + DEGREE_DEN - 1
        ) // DEGREE_DEN
        return exact_lower - base_upper - already_counted

    worst = min(first(d) for d in range(low, high + 1))
    return (locked_base(n, L) + worst - rank.entropy(n, L)) // rank.LOG


@cache
def gain(n, m):
    """Minimum improvement from a reserved leaf, with the degree correction already charged."""
    return reserved_gain(n, m, 2, (m - 1) // 2 - n - 4)


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("points", type=int)
    ap.add_argument("members", type=int)
    args = ap.parse_args()
    print(gain(args.points, args.members))
