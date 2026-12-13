"""Integer, quadratic and rational checks. Python 3.10 or later."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import prod
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")

# Uses the earlier upward flow checker on two distinct laws and posets.
rates = Path(__file__).resolve().parents[3] / "research/full-conjecture/union-products/check_rates.py"
fit = run_path(str(rates))["fit"]


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def mul(x, y):
    # Pairs a,b represent a+b*phi where phi^2 = phi+1.
    a, b = x
    c, d = y
    return a*c+b*d, a*d+b*c+b*d


def sign(x):
    a, b = x
    t = 2*a + b
    if b < 0:
        return -sign((-a, -b))
    if t >= 0:
        return int(t > 0 or b > 0)
    return int(5*b*b > t*t)*2-1


def powers(g, n):
    a = [(1, 0)]
    for _ in range(n):
        a.append(mul(a[-1], g))
    return a


def poly(n):
    plus = powers((0, 1), n)
    minus = powers((-1, 1), n)
    p = [(0, 0)]
    for x in range(1 << n):
        p.append(add(p[-1], plus[x.bit_count()]))
    return plus, minus, p


def scalar(n):
    # Insert in decreasing set order. All required strict unions are
    # larger than the new row and must already have been inserted.
    plus, minus, p = poly(n)
    cases = cubes = 0
    family = []

    def visit(mask, top, val):
        nonlocal cases, cubes
        for i in range(top):
            if not all(x | i == x or mask >> (x | i) & 1 for x in family):
                continue
            family.append(i)
            cur = add(val, minus[i.bit_count()])
            w, t = mul(cur, cur)
            cmp = sign(add(p[len(family)], (-w, -t)))
            cube = len(family) == 1 << family[0].bit_count()
            assert cmp >= 0 and (cmp == 0) == cube
            cases += 1
            cubes += cube
            visit(mask | (1 << i), i, cur)
            family.pop()

    visit(0, 1 << n, (0, 0))
    print("Golden-ratio polynomial checks =", cases, "equalities =", cubes)


def law_cases():
    for mask in range(1, 1 << 16):
        members = [x for x in range(16) if mask >> x & 1]
        if not all(mask >> (a | b) & 1 for a, b in combinations(members, 2)):
            continue
        marks = {}
        for s in range(16):
            a = max((x for x in members if not x & s), default=None)
            if a is not None:
                marks.setdefault(a, s)
        assert sorted(marks) == members
        assert all((s & t) in marks.values() for s in marks.values() for t in range(16))
        for b in (1, 2):
            yield [(x, marks[x], b**(4-x.bit_count())) for x in members]


@cache
def entropy(a, b):
    return Fraction((a+b)**(a+b), a**a * b**b)


def poset_cost(freq, flip):
    # A decreasing fit is an increasing fit on complemented labels.
    return fit(tuple(sorted((x ^ flip, c) for x, c in freq.items())))


def costs(rows):
    # All quantities encode 2^(M times the corresponding bit cost).
    X, R = [], []
    for S in range(16):
        xvals, rvals = Counter(), Counter()
        for x, r, c in rows:
            xvals[x & S] += c
            rvals[r & S] += c
        X.append(xvals)
        R.append(rvals)
    g = [1]
    strict = 0
    for S in range(16):
        if S:
            choices = []
            for i in (1, 2, 4, 8):
                if i & S:
                    v = g[S ^ i]
                    for r, a in R[S].items():
                        if not r & i:
                            b = R[S][r | i]
                            v *= entropy(a, b) if a >= b else 2**(a+b)
                    choices.append(v)
            g.append(max(choices))
        D = poset_cost(R[S], S)
        C = poset_cost(X[S], 0)
        assert g[S] <= D <= C
        strict += D < C
    return strict


def partitions(rows):
    # Verify every mixed inequality by clearing denominators.
    prod_mass = prod(c**c for x, r, c in rows)
    caps = []
    for i in (1, 2, 4, 8):
        a = sum(c for x, r, c in rows if x & i)
        b = sum(c for x, r, c in rows if r & i)
        caps.append(entropy(a, b))
    budget = [prod_mass * prod(c for i, c in enumerate(caps) if S >> i & 1)
              for S in range(16)]
    cases = 0
    for U in range(16):
        for T in range(16):
            if U & T:
                continue
            counts = Counter()
            for x, r, c in rows:
                counts[(x & U) | (r & T)] += c
            assert prod(c**c for c in counts.values()) <= budget[15 ^ U ^ T]
            cases += 1
    return cases


def vector():
    count = strict = parts = 0
    for rows in law_cases():
        strict += costs(rows)
        parts += partitions(rows)
        count += 1
    print("Laws =", count, "mixed inequalities =", parts)
    print("Projection comparisons =", count*16, "strict between capacities =", strict)


if __name__ == "__main__":
    scalar(5)
    vector()
