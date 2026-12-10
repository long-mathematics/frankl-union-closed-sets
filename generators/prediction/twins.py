"""Upper bound for the ambiguous one-mass in a linear generator system.

Call a1(groups, k, d, x) with x a fractions.Fraction in (0, 1).
Each of the k pairs (l, r) gives the future count and earlier selected
count in one star, excluding the current generator.  Counts must retain
the individual stars until after evaluating a1.
"""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb


@lru_cache(maxsize=None)
def _polynomials(D, h, blocks):
    """Enumerate the coverage polynomials for h exterior points.

    Each mixed block (p,z) consists of p known ones and z known zeros in
    exchangeable positions.  A site mask indicates which blocks meet that
    point.  Relabeling the h exterior points does not affect coverage.
    """
    size = len(blocks)
    denominator = 1
    for p, z in blocks:
        denominator *= comb(p + z, p)
    masks = [j for j in range(1 << size) if j.bit_count() <= D]
    polys = set()
    for sites in combinations_with_replacement(masks, h):
        hits = [[bool(mask & (1 << j)) for mask in sites]
                for j in range(size)]
        if any(sum(row) > p + z for row, (p, z) in zip(hits, blocks)):
            continue
        coeff = [0] * (D * h + 1)
        for subset in range(1 << h):
            chosen = [i for i in range(h) if subset & (1 << i)]
            exponent = D * len(chosen)
            weight = (-1) ** len(chosen)
            for row, (p, z) in zip(hits, blocks):
                n = sum(row[i] for i in chosen)
                exponent -= n
                weight *= comb(p + z - n, p)
            coeff[exponent] += weight
        polys.add(tuple(coeff))
    return denominator, tuple(sorted(polys))


@lru_cache(maxsize=None)
def _coverage(D, h, blocks, x):
    denominator, polys = _polynomials(D, h, blocks)
    best = Fraction(0)
    for poly in polys:
        value = Fraction(0)
        for coeff in reversed(poly):
            value = (1 - x) * value + coeff
        best = max(best, value / denominator)
    assert 0 <= best <= 1
    return best


def a1(groups, k, d, x, cap=3):
    """Upper bound on Pr(current bit is 1 and ambiguous | local counts).

    cap bounds how many mixed blocks are used together.  Three suffices
    for all mixed blocks at k=4.  Smaller caps remain valid.
    """
    x = Fraction(x)
    groups = tuple(groups)
    D = d - 1
    assert 0 < x < 1 and k >= 1 and d >= 2 and cap >= 0
    assert len(groups) == k
    assert all(l >= 0 and r >= 0 and l + r <= D for l, r in groups)
    if (0, 0) in groups:
        return Fraction(0)
    pending = sorted(l for l, r in groups if r == 0)
    v = sum(r for l, r in groups)
    initial = tuple(sorted((r, D-l-r) for l, r in groups
                           if r and D-l-r))
    scenarios = {initial: Fraction(1)}
    b = 1 - (1 - x) ** D
    failure = Fraction(0)
    for j, s in enumerate(pending):
        m = v + j
        c = b ** max(0, k-1-m)
        next_scenarios = defaultdict(Fraction)
        for all_blocks, mass in scenarios.items():
            blocks = all_blocks[:cap]
            h = max(0, k-1-m + sum(p for p, z in blocks))
            mean = min(c, _coverage(D, h, blocks, x)) if blocks else c
            improved = (1-c)**s + s * (1-c)**(s-1) * (c-mean)
            improved = max(improved, 1-s*mean)
            failure += mass * (1-x)**s * improved
            # To reach the next term this star must have a future one.
            # Inspect its future positions in independent random order.
            for a in range(s):
                zeroes = D-s+a
                extra = ((1, zeroes),) if zeroes else ()
                key = tuple(sorted(all_blocks + extra))
                next_scenarios[key] += mass * (1-x)**a * x
        scenarios = next_scenarios
    assert 0 <= failure <= 1
    return x * (1 - failure)
