"""Entropy correction for revealing a comparable leaf and center together."""
from functools import cache
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "rank-entropy"))
import verify as rank


@cache
def locked_base(n, residual):
    """Recompute the deterministic-absence bound with two coordinates reserved."""
    q = (residual + n - 1) // 2
    bound = [0] * (residual + 1)
    for t in range(2, residual + 1):
        bound[t] = max(bound[v] + bound[t - v] + v for v in range(1, t // 2 + 1))
    impossible = 10**100

    @cache
    def cost(j, d):
        if d == 1:
            assert j >= 2
            return min((q - b) * rank.split(b, 2) for b in (2, min(q, j)))
        return min((q - b) * ((d - 1) * rank.split(1, 1) + rank.split(b - d + 1, 1))
                   for b in (d, min(q, j + d)))

    @cache
    def best(s, j, previous):
        if j >= q:
            return 0
        if s <= 2 or residual - j > 2**s:
            return impossible
        low = max((previous + 1) // 2, (3 * (n - s + 1) + 1) // 2 - j, 2 if j < 2 else 1)
        high = min(residual - q, (residual - j) // 2, bound[residual - j] // (s - 2))
        return min((cost(j, d) + best(s - 1, j + d, d) for d in range(low, high + 1)),
                   default=impossible)

    assert residual - 4 >= q
    dp = best(n, 0, 2)
    assert 0 <= dp < impossible
    return (16180339 * q * residual * rank.logs(residual)[0] + 3819660 * dp) // 10**7


@cache
def gain(n, members):
    """Integer additive gain after removing the common 4.48 degree-deficit term."""
    if n not in range(15, 22) or members not in range(137, 151, 2):
        raise ValueError("Expected an odd normalized frontier case")
    residual = members - n - 2
    k = (members - 1) // 2 - n
    q = residual - k
    assert 448 * 10**7 * rank.LOG < 400 * 16180339 * rank.logs(2)[0]

    def prefix(center, leaf):
        x = (residual - center, center - leaf, leaf)
        y = (x[0]**2, (residual - leaf)**2 - x[0]**2, residual**2 - (residual - leaf)**2)
        out = sum(v * rank.logs(residual**2, v)[0] for v in y)
        inp = sum(v * rank.logs(residual, v)[1] for v in x)
        base = (1618034 * q * inp + 999999) // 10**6
        deficit = (448 * rank.LOG * (2 * k - center - leaf) + 99) // 100
        return out - base - deficit

    extra = min(prefix(center, leaf)
                for center in range(6, k + 1)
                for leaf in range(2, center - 3))
    return (locked_base(n, residual) + extra - rank.entropy(n, residual)) // rank.LOG


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("points", type=int)
    ap.add_argument("members", type=int)
    args = ap.parse_args()
    print(gain(args.points, args.members))
