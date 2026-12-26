"""Cross-check all section scores with exact fractions and suffix maxima.

Run after check.py, which checks syntax, all subdivisions and global bounds.
"""
from fractions import Fraction as F
from functools import cache
from itertools import accumulate
from math import lcm
from pathlib import Path
import gzip
import json

GRID = 12288
K = 512
EDGES = [0]+list(accumulate(k.bit_count() for k in range(K)))
DEGREE = [0]+[F(2*EDGES[j], j) for j in range(1, K+1)]


def psi(t, depth):
    # Sum of triangular waves with a piecewise linear remainder.
    total, period = 0, GRID
    for _ in range(depth):
        x = t % period
        total += min(x, period-x)
        period //= 2
    x = min(t % period, period-t % period)
    return total + min(2*x, period-x)


def nodes(depth):
    return sorted({(6*j+z)*(GRID//(6 << depth))
                   for j in range(1 << depth) for z in (0, 2, 3, 4, 6)})


def interval(a, u, lo, hi, H, depth, tree, free_max):
    grid = nodes(depth)
    knots = [x for x in grid if x < hi]+[hi]
    excess = [psi(x, depth)-2*x for x in knots]
    c = min([F(1)]+[F(psi(x, depth), x) for x in grid+[GRID-lo] if 0 < x <= GRID-lo])
    n = len(knots)

    @cache
    def cut(ell, q, j):
        tau = F(min(ell, max(0, 2*ell-j)), ell)
        cost = F(0)
        if q:
            tau *= min(F(1), F(q, j))
            cost = min(F(1, 3*q), max(F(0), F(ell-j, ell*j)))
        return (a+(1+u-c*tau)*DEGREE[j])/j-F(2, max(ell, j))-cost

    def visit(node, restrictions):
        if node[0]:
            j, idx, left, right = node
            yield from visit(left, restrictions+[(j, 0, idx)])
            yield from visit(right, restrictions+[(j, idx, n-1)])
            return
        weights = list(zip(node[1::3], node[2::3], node[3::3]))
        upto = min(K, max(H+1, 2*max(ell for ell, q, w in weights)))
        mass = sum(w for ell, q, w in weights)
        b = [F(0)]+[sum(cut(ell, q, j)*w for ell, q, w in weights)/mass
                    for j in range(1, upto+1)]
        b[H+1] = max([F(0), free_max[upto+1], (a+9*(1+u)-2)/K]+b[H+1:])
        fees = [F(0)]+[F(sum(w for ell, q, w in weights if ell <= j and (not q or q > j)),
                         mass*j*(j+1)) for j in range(1, H+1)]
        den = lcm(*(v.denominator for v in b[1:H+2]+fees))
        rhs = [int(den*x) for x in b[:H+2]]
        table = [rhs[H+1]*hi]*n
        for j in range(H, 0, -1):
            low = max([0]+[mn for hit, mn, mx in restrictions if hit == j])
            high = min([n-1]+[mx for hit, mn, mx in restrictions if hit == j])
            fee, rate = int(fees[j]*den), rhs[j]-rhs[j+1]
            run = None
            for idx in range(n-1, -1, -1):
                if table[idx] is not None and low <= idx <= high:
                    cand = table[idx]+rate*knots[idx]-excess[idx]*fee
                    if run is None or cand > run:
                        run = cand
                table[idx] = run
        yield F(table[0], GRID*den)

    return list(visit(tree, []))


def audit(record):
    a, u, end, cap, rows = record
    a, u = F(a, 300000), F(u, 300000)
    free = [0]+[(a+(1+u)*DEGREE[j]-2)/j for j in range(1, K+1)]
    free_max = list(accumulate(free[::-1], max))[::-1]+[F(0)]
    lo, values = 0, []
    for hi, H, depth, tree in rows:
        values.extend(interval(a, u, lo, hi, H, depth, tree, free_max))
        lo = hi
    if lo != end or max(values) > F(cap, 10**6):
        raise ValueError(record[:4])
    return len(values)


if __name__ == "__main__":
    path = Path(__file__).with_name("certificate.json.gz")
    scores = json.loads(gzip.decompress(path.read_bytes()))["scores"]
    count = sum(audit(record) for record in scores.values())
    print(f"Exact reverse traversal passed for {len(scores)} tables and {count} leaves.")
