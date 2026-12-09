#!/usr/bin/env python3
"""Exact checks for the accompanying Frankl conditioned-coverage note.

No dependencies beyond Python's standard library. These checks verify finite
counts and rational certificates; the general proofs are in the note.
This script does NOT prove the unrestricted union-closed sets conjecture.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import reduce
from operator import or_


def unions(generators):
    result = {0}
    for g in generators:
        result.update(a | g for a in tuple(result))
    return result


def union_mask(generators, selection):
    return reduce(or_, (g for j, g in enumerate(generators)
                        if selection & (1 << j)), 0)


def mask(elements):
    return sum(1 << (x - 1) for x in elements)


def certificate(k, K, s, c=Q(23, 100)):
    a = c / K
    # Raising both nonnegative sides to integer s avoids irrational arithmetic.
    lhs = Q(1, 2)**s * Q(3, 4)**k
    rhs = (a * (1 - a)**(2*K))**s
    assert lhs <= rhs, (k, K, s, c)
    assert 3 * (k + 1)**s <= 4 * k**s
    absent = Q(1, 8) / (1-a)**(6*K-3)
    assert absent < Q(1, 2)
    return {
        "parameters": (k, K, s, str(c)),
        "a": str(a),
        "absence_bound_decimal": float(absent),
    }


def check_certificates():
    for k, K, s in [(14, 14, 1), (33, 33, 2), (55, 55, 3),
                    (14, 16, 1)]:
        print("Exact LLL certificate:", certificate(k, K, s))
    for k, c in [(14, Q(91, 500)), (15, Q(2, 15))]:
        print("Improved linear certificate:", certificate(k, k, 1, c))
    # Rational lower bounds for logarithms used in the analytic continuation.
    assert Q(112, 81) > Q(69, 50)
    assert 2 * (Q(1, 2) + Q(1, 2)**3/3 + Q(1, 2)**5/5) == Q(263, 240)
    assert Q(263, 240) > Q(273, 250)
    assert 4 * Q(1, 5) == Q(4, 5)
    assert Q(27, 50) > Q(1, 2)


def check_regular_obstruction():
    triples = [
        (1, 7, 8), (2, 7, 8), (3, 9, 10), (4, 7, 8),
        (5, 9, 10), (6, 9, 10), (1, 2, 11), (2, 3, 12),
        (3, 4, 12), (4, 5, 12), (5, 6, 11), (1, 6, 11),
    ]
    g = list(map(mask, triples))
    assert len(set(g)) == 12
    assert all(a.bit_count() == 3 for a in g)
    assert all(sum(bool(a & (1 << i)) for a in g) == 3 for i in range(12))
    family = unions(g)
    # A separate enumeration uses only the canonical closure test.
    second = {u for u in range(1 << 12)
              if reduce(or_, (a for a in g if a & u == a), 0) == u}
    assert family == second
    counts = [sum(bool(u & (1 << i)) for u in family) for i in range(12)]
    assert len(family) == 258
    assert counts == [153, 155, 155, 155, 155, 153,
                      178, 178, 178, 178, 128, 134]
    assert 2 * counts[10] < len(family)
    assert max(counts) * 2 > len(family)
    flags = [(0, 0), (1, 0), (0, 1), (1, 1)]
    table = [[sum(tuple((u >> i) & 1 for i in (6, 8, 10, 11))
                  == (p, q, x, y) for u in family)
              for x, y in flags] for p, q in flags]
    assert table == [[1, 6, 6, 16], [7, 13, 14, 17],
                     [7, 13, 14, 17], [49, 28, 32, 18]]
    print("Regular all-point obstruction: 258 unions; counts", counts)
    print("Four-flag table:", table)
    # Twin blow-up makes the same obstruction 15-uniform on 60 points.
    t = 5
    blocks = [((1 << t)-1) << (t*i) for i in range(12)]
    blown = [reduce(or_, (blocks[x-1] for x in triple), 0)
             for triple in triples]
    blown_family = unions(blown)
    assert all(a.bit_count() == 15 for a in blown)
    assert all(sum(bool(a & (1 << i)) for a in blown) == 3 for i in range(60))
    assert len(blown_family) == 258
    assert sum(bool(u & (1 << (10*t))) for u in blown_family) == 128
    print("15-uniform twin blow-up: same 258 unions and rare-point count 128.")


def check_dense_lll_obstruction():
    g = [15 ^ (1 << i) for i in range(4)]
    family = unions(g)
    assert len(family) == 6
    bad_counts = [0] * 4
    canonical = Counter()
    for b in range(16):
        u = union_mask(g, b)
        bad = [not (b & (1 << j)) and (a & u == a)
               for j, a in enumerate(g)]
        for j in range(4):
            bad_counts[j] += int(bad[j])
        if not any(bad):
            canonical[u] += 1
    assert bad_counts == [4, 4, 4, 4]
    assert set(canonical) == family
    assert set(canonical.values()) == {1}
    assert Q(1, 4) > Q(27, 256)
    assert [sum(bool(u & (1 << i)) for u in family)
            for i in range(4)] == [4] * 4
    print("Dense LLL obstruction: each exact bad-event probability = 1/4;")
    print("  the product of four LLL inequalities is impossible.")


def check_uniformization():
    examples = [[1, 3], [3, 5, 6], [7, 11, 13, 14]]
    for g in examples:
        fibers = Counter(union_mask(g, b) for b in range(1 << len(g)))
        canonical = Counter()
        for b in range(1 << len(g)):
            u = union_mask(g, b)
            if all(bool(b & (1 << j)) == (a & u == a)
                   for j, a in enumerate(g)):
                canonical[u] += 1
        assert set(canonical) == set(fibers)
        assert set(canonical.values()) == {1}
        for a in fibers:
            for b in fibers:
                if a & b == a:
                    assert fibers[a] <= fibers[b]
        denominator = sum(Q(fibers[a], 1 << len(g))/fibers[a]
                          for a in fibers)
        assert denominator == Q(len(fibers), 1 << len(g))
    print("Canonical selections and inverse-fiber identities: exact checks passed.")


def check_upper_family_obstruction():
    f = [0, 3, 12, 13, 14, 15]
    mu = [Q(w, 8) for w in [1, 2, 1, 1, 1, 2]]
    a = [Q(w, 8) for w in [1, 1, 3, 3]]
    assert all(x | y in f for x in f for y in f)
    assert all(mu[i] <= mu[j] for i, x in enumerate(f)
               for j, y in enumerate(f) if x & y == x)
    marginals = [sum(mu[j] for j, x in enumerate(f) if x & (1 << i))
                 for i in range(4)]
    assert marginals == [Q(5, 8)] * 4
    for b in range(1, 1 << len(f)):
        selected = [j for j in range(len(f)) if b & (1 << j)]
        if not all(k in selected for j in selected for k in range(len(f))
                   if f[j] & f[k] == f[j]):
            continue
        frequencies = [Q(sum(bool(f[j] & (1 << i)) for j in selected),
                         len(selected)) for i in range(4)]
        assert max(frequencies) >= Q(2, 3)
        assert sum(a[i] * frequencies[i] for i in range(4)) >= Q(5, 8)
    print("Upper-family mixture obstruction: all marginals = 5/8 exactly.")


if __name__ == "__main__":
    check_certificates()
    check_regular_obstruction()
    check_dense_lll_obstruction()
    check_uniformization()
    check_upper_family_obstruction()
    print("All exact checks passed. The full Frankl conjecture remains unproved here.")
