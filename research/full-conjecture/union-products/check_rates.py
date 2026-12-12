"""Exact finite examples for product-rates.md. Python 3.10 or later."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import permutations, product
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def families(n):
    for mask in range(1, 1 << (1 << n)):
        F = frozenset(x for x in range(1 << n) if mask >> x & 1)
        if all(x | y in F for x in F for y in F):
            yield F


@cache
def upward_sets(V):
    return [T for mask in range(1, 1 << len(V))
            if (T := tuple(x for i, x in enumerate(V) if mask >> i & 1))
            and all(x | y != y or y in T for x in T for y in V)]


@cache
def fit(entries):
    P = dict(entries)
    m = sum(P.values())
    V = tuple(sorted(P))
    remaining = V
    v = {}
    # Repeatedly choose an upper set with greatest mean input mass.
    # Check its output rather than relying on this algorithm being correct.
    while remaining:
        best = max(upward_sets(remaining), key=lambda T: Q(sum(P[x] for x in T), len(T)))
        for x in best:
            v[x] = Q(sum(P[j] for j in best), m*len(best))
        remaining = tuple(x for x in remaining if x not in best)
    assert all(v[x] <= v[y] for x in V for y in V if x | y == y)
    assert sum(v.values()) == 1
    for block in set(v.values()):
        W = tuple(x for x in V if v[x] == block)
        assert m*len(W)*block == sum(P[x] for x in W)
        # Existence of the upward flow within this block by the cut test:
        # all sources of any upper set must stay there. Conversely the
        # possible destinations of any sources form their upward closure.
        for T in upward_sets(W):
            assert sum(P[x] for x in T) <= m*len(T)*block
    # exp(m times capacity) by cross entropy, an exact fraction.
    result = prod(v[x]**(-P[x]) for x in V)
    assert prod(Q(m, P[x])**P[x] for x in V) <= result <= len(V)**m
    return result


def projections():
    count = smaller = intermediate = 0
    for F in families(4):
        m = len(F)
        for S in range(16):
            P = Counter(x & S for x in F)
            # With the full ground the distribution is already uniform.
            ans = m**m if S == 15 else fit(tuple(sorted(P.items())))
            uniform = len(P)**m
            lower = prod(Q(m, y)**y for y in P.values())
            count += 1
            smaller += ans < uniform
            intermediate += lower < ans < uniform
    assert fit(((0, 4), (1, 1))) == 2**5
    assert fit(((0, 2), (1, 2), (5, 1))) == 3**5
    assert 3*3 < 2*5
    print(f"projections={count} below_log_count={smaller} strictly_intermediate={intermediate}")


def word_union(x, y):
    return tuple(a | b for a, b in zip(x, y))


def closure(word):
    V = sorted(set(word))
    return {v for v in product(V, repeat=len(word))
            if any(word_union(v, u) == v for u in permutations(word))}


def exact_types():
    # Two different laws on three points. Test the upper construction's
    # witnesses in both directions, with every projection.
    tested = 0
    for x, y in [((0, 1, 3), (0, 2, 6)), ((0, 1, 2, 3), (0, 5, 5, 5)),
                 ((0, 3, 3, 7), (1, 2, 3, 3))]:
        A, B = closure(x), closure(y)
        assert all(word_union(u, v) in D for D in (A, B) for u in D for v in D)
        for S in range(8):
            out = {tuple(w & S for w in word_union(u, v)) for u in A for v in B}
            # All possible enlargements of exact joint types.
            C = {(i | j) & S for i in x for j in y}
            up = set()
            for u, v in product(set(permutations(x)), set(permutations(y))):
                options = [[c for c in C if (c | (a & S)) == c]
                           for a in word_union(u, v)]
                up.update(product(*options))
            assert up == out
            tested += 1
    print("projected products with exact-type witnesses", tested)


def shifts():
    # The circular sampler with rational conditional masses and a direct
    # hit interval of count h in a total of n equal intervals.
    checks = 0
    for n in range(1, 70):
        for h in range(1, n+1):
            k = (n+h-1)//h
            counts = [Counter() for _ in range(k)]
            for start in range(n*k):
                indices = [((start+j*n) % (n*k))//k for j in range(k)]
                assert min(indices) < h
                for c, i in zip(counts, indices):
                    c[i] += 1
            assert all(len(c) == n and set(c.values()) == {k} for c in counts)
            checks += 1
    print("conditional circular samplers", checks)


if __name__ == "__main__":
    projections()
    exact_types()
    shifts()
