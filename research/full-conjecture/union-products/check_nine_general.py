"""Arithmetic and finite examples for the nine-block theorem.

These are local tests, not a check of the fourteen-point theorem.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb, prod
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")

synthetic = run_path(str(Path(__file__).with_name("check_nine.py")))["synthetic"]


def splits(n, low=2):
    if n == 0:
        yield ()
    for a in range(low, n+1):
        for rest in splits(n-a, a):
            yield (a,)+rest


def support_score():
    table = {
        (2, 2, 3): (3, 1), (2, 5): (4, 3), (3, 4): (2, 3),
        (2, 2, 2, 2): (0, 6), (2, 2, 4): (4, 4), (2, 3, 3): (4, 3),
        (2, 6): (8, 7), (3, 5): (5, 4), (4, 4): (4, 3)
    }
    seen = set()
    for n in (7, 8):
        for split in splits(n):
            if len(split) == 1:
                continue
            seen.add(split)
            # Enumerate allowed subsets directly, with the first two
            # positions in each group fixed as the copies.
            allowed = Counter()
            for s in range(1 << n):
                y = s
                for r in split:
                    if y & 3 and y & ((1 << r)-1) != (1 << r)-1:
                        break
                    y >>= r
                else:
                    allowed[s.bit_count()] += 1
            T, Q = table[split]
            assert (allowed[3], allowed[4]) == (T, Q)
            assert (2*T+Q <= 35 if n == 7 else 10*T+4*Q <= 230)
    assert seen == set(table)

    # Multiply the linear forms by six.
    six = (-3, -2, 5, 60, 0)
    seven = (-12, -6, 10, 60, 300)
    eight = (-60, -24, 30, 120, 300)
    for k in range(3, 8):
        j = k-3
        assert seven[j] == (7-k)*six[j] + 300*(k == 7)
        assert eight[j] == (8-k)*seven[j]
        assert (9-k)*eight[j] == 120*(2*k-9)
    for T, Q, V in product(range(21), range(16), range(7)):
        if 3*T <= 4*(6-V)+10*V:
            assert -3*T-2*Q+5*V+60 >= 0
            assert 10*T+4*Q-5*V <= 230
    assert -3*10-2*5+5 == -35
    assert 8*(-35)+50 == -230
    assert 20*(-32) < 20*72-9*230 <= 20*(-31)

    G = [x for x in range(512) if x.bit_count() >= 8
         or (x < 128 and x.bit_count() >= 3)]
    assert all(x | y in G for x in G for y in G)
    score = sum(2*x.bit_count()-9 for x in G)
    assert score == -21
    print("group partitions", len(seen), "seven-index core example", score)


def triple_budget():
    count = 0
    for x, y, z in product(range(51), repeat=3):
        assert x+y+z-x*y-y*z-z*x <= max(x, y, z)
        if x:
            assert y+z <= x*y+x*z
        count += 1
    assert 4*(18*5-7-7*5) > 5*7*5
    for t in range(2, 1001):
        need = 3*(t-1)+30*max(t-6, 0)+30*max(t-8, 0)
        if t >= 10:
            assert need == 63*t-423
            assert 2*need <= 5*t*t
        elif t >= 6:
            assert need <= 2*t*t
        else:
            assert need <= t*t
        if t >= 6:
            assert 2*min(2*t*(t-1)**2, (t-1)**2*t*t) >= 5*t*t
            for b in range(1, t+1):
                a = 3*(t-1)*b//t
                assert a >= 2*b
                if t >= 10 and b >= 2:
                    assert 2*a >= 5*b
    assert 126**2-4*5*846 == -1044 < 0
    print("triple exterior tests", count, "budgets through 1000 and discriminant", -1044)


def classes():
    # Check the grouping of charges on the nine labelled indices.
    I = set(range(9))
    X = {0, 1, 2}
    assert sum(len(set(S) & X) == 1 for S in combinations(I, 4)) == 60
    assert sum(not X.intersection(P) for P in combinations(I, 2)) == 15
    for q in range(57):
        assert 6*(9-q)+comb(q, 2) > 6*5
    assert -31+6*6 == 5
    for r in range(3, 8):
        P = {0, 1}
        C = set(range(2, 2+r))
        claims = [S for S in map(set, combinations(I, 4)) if P <= S
                  and len(C-S) >= 3 and C & S]
        assert len(claims) <= 12*{3: 0, 4: 1}.get(r, 3)
    for r in range(2, 7):
        P = {0, 1, 2}
        C = set(range(3, 3+r))
        for transversal in (False, True):
            if r < 3 and not transversal:
                continue
            claims = [S for S in map(set, combinations(I, 4)) if P <= S
                      and len(C-S) >= 3 and (transversal or C & S)]
            lower = 2*r-3 if transversal else 2*r-4
            assert 4*len(claims)+12 <= 12*lower
    count = 0
    for x, y, z, w in product(range(15), repeat=4):
        if sum(a > 0 for a in (x, y, z, w)) >= 3:
            assert x+y+z+w-x*y*z-x*y*w-x*z*w-y*z*w <= 2
        count += 1
    for x, y in product(range(41), repeat=2):
        assert x+y-12 <= max(0, x-6)+max(0, y-6)
        assert max(0, x-6)+max(0, y-6) <= max(0, x+y-6)
    print("four-index exterior tests", count, "possible short-exterior uses", 60)


def example(vary, groups):
    F, sizes = synthetic(vary, groups, exterior=2)

    def weight(x):
        return prod(sizes.get((i, a), 1) for i, a in enumerate(x))

    def supp(x):
        return frozenset(i for i, a in enumerate(x) if a)

    def partial(x):
        return frozenset(i for i, a in enumerate(x) if a > 1)

    m = sum(map(weight, F))
    S = frozenset(range(4))
    G = {supp(x) for x in F if any(x)}
    assert all(len(R) >= 3 and R & S for R in G)
    assert all(2*sum(weight(x) for x in F if x[i]) < m for i in S)
    assert any(2*sum(weight(x) for x in F if x[i]) >= m for i in range(4, 9))
    removed = sum(weight(x) for x in F if supp(x) == S and len(partial(x)) >= 3
                  and all(partial(x) & R for R in G))
    assert removed

    # Work per concrete exterior. Multiply by its multiplicity only after
    # taking the positive part. Positions outside S have indices 4 to 8.
    by_ext = defaultdict(Counter)
    triples = Counter()
    for x in F:
        trace = supp(x) & S
        by_ext[x[4:]][trace] += weight(x[:4])
        if len(supp(x)) == 3:
            triples[supp(x)] += weight(x)
    E = gain = single = 0
    for L, u in by_ext.items():
        n = weight((0,)*4 + L)
        v = [u[frozenset({i})] for i in S]
        excess = sum(v)-2*u[S]-sum(c for J, c in u.items() if len(J) == 3)
        E += n*excess
        if not any(L):
            assert excess <= -2*removed
        if excess > 0:
            assert sum(a > 0 for a in L) == 2
            assert 1 <= sum(a > 0 for a in v) <= 2
            assert excess <= sum(max(0, x-6) for x in v)
            gain += n*excess
            single += n*sum(max(0, x-6) for x in v)
    budget = sum(max(0, count-6) for X, count in triples.items() if len(X & S) == 1)
    assert E >= 0 and 2*removed <= gain <= single <= budget
    print("short exterior, rows", m, "removed", removed,
          "positive excess", gain, "bound", budget)


if __name__ == "__main__":
    support_score()
    triple_budget()
    classes()
    scale = 100000
    one = [([0], 170, scale, 1)]+[
        (pair, 10, scale, j+2) for j, pair in enumerate(combinations((1, 2, 3), 2))]
    example(range(4), one)
    example(range(3), one)
    example(range(4), [([0], 15, 15*scale, 1), ([1], 15, 15*scale, 1),
                       ([2, 3], 60, scale, 2)])
