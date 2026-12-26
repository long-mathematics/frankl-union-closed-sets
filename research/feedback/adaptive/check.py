"""Integer and rational checks, Python 3.10+."""
import json
from fractions import Fraction as Q
from itertools import combinations
from math import comb, ceil
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")


def subsets(U):
    for d in range(len(U)+1):
        for s in combinations(sorted(U), d):
            yield frozenset(s)


def points(text):
    S = frozenset(map(int, text))
    assert len(S) == len(text)
    return S


def six():
    rec = json.loads(Path(__file__).with_name('six.json').read_text())
    G = list(map(points, rec['edges']))
    V = frozenset().union(*G)
    assert len(set(G)) == 6 and V == set(range(1, 7)) and all(len(e) == 4 for e in G)
    assert all(sum(e <= U for e in G) < 5 for U in subsets(V) if len(U) == 5)
    w = dict(enumerate(rec['weights'], 1))
    assert set(w) == V and all(type(x) is int and x > 0 for x in w.values())
    petals = {v: [e-{v} for e in G if v in e] for v in V}
    nbr = {v: frozenset().union(*P) for v, P in petals.items()}
    a = {}
    for v, X, p, x in rec['choices']:
        X, p = points(X), points(p)
        assert v in V and p in petals[v] and X <= nbr[v]
        assert all(not g <= X for g in petals[v])
        assert (v, X, p) not in a and type(x) is int and x > 0
        a[v, X, p] = x
    sources = checks = 0
    for v in V:
        P = petals[v]
        for X in subsets(nbr[v]):
            if not any(g <= X for g in P):
                assert sum(a.get((v, X, g), 0) for g in P) == w[v]
                sources += 1
        for T in subsets(nbr[v]):
            R = T.intersection(*(g for g in P if g <= T))
            costs = {D: sum(a.get((v, T-D, g), 0) for g in P if D <= g)
                     for D in subsets(R) if D}
            for S in subsets(R):
                if not S:
                    continue
                for A in subsets(S):
                    b = 1 + len(A)
                    charge = sum(x for D, x in costs.items() if A <= D <= S)
                    budget = sum(w[i] for i in S-A)*Q(1, b)
                    if A:
                        budget += sum(w[i] for i in A)*Q(1, b-1)
                    assert charge <= budget
                    checks += 1
    prices = [(v, points(S), x) for v, S, x in rec['prices']]
    assert all(v in V and S <= nbr[v] and type(x) is int and x > 0 and
               not any(g < S for g in petals[v]) for v, S, x in prices)
    gaps = [sum(x*((1 << len(S & g))-1) for i, S, x in prices if i == v)
            - sum(x for i, S, x in prices if v in S)
            for v in V for g in petals[v]]
    assert min(gaps) > 0
    print('six points, weights', list(w.values()), 'old minimum price gap', min(gaps))
    print('sources', sources, 'positive choices', len(a), 'budget checks', checks)


def threshold(k):
    return Q((1 << k)-k-1, k*(k-1))


def old(k):
    return Q((k+1)*(1 << (k-2))-k, k*(k-1))


def compare():
    for k in range(2, 81):
        for s in range(1, k):
            load = sum(comb(s, d)*Q(k-s, k-s+d) for d in range(1, s+1))
            assert load <= s*threshold(k)
            if s >= k-2:
                assert load == s*threshold(k)
        if k <= 12:
            print('k', k, 'new', threshold(k), 'old lower bound', old(k),
                  'degree ceilings', ceil(threshold(k)), ceil(old(k)))
        if k >= 6:
            assert old(k) - threshold(k) >= 1
    print('scalar inequalities checked through k = 80')


def negative():
    # At a centre with d disjoint groups, enumerate the other bits.
    for k, d in [(5, 1), (6, 1), (7, 2), (8, 2)]:
        block = (1 << k)-1
        removed = [x for x in range(1 << (k*d)) if all(
            ((x >> (k*j)) & block).bit_count() <= k-2 for j in range(d))]
        b = (1 << k)-k-1
        assert len(removed) == b**d
        for j in range(k*d):
            assert sum(1-2*((x >> j) & 1) for x in removed) == (k-1)*b**(d-1)
        assert d < threshold(k)
        print('removed cube rows', k, d, len(removed))


if __name__ == '__main__':
    six()
    compare()
    negative()
    print('PASS')
