"""Integer checks accompanying equivalence.md. The proof is independent of these."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, permutations, product
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def join(A, B):
    return frozenset(x | y for x in A for y in B)


def families(n):
    for m in range(1, 1 << (1 << n)):
        A = frozenset(i for i in range(1 << n) if m >> i & 1)
        if join(A, A) == A:
            yield A


def triples():
    count = 0
    for A, B, C in combinations_with_replacement(families(3), 3):
        AB, AC, BC = join(A, B), join(A, C), join(B, C)
        ABC = join(AB, C)
        assert len(ABC)**2 <= len(AB)*len(AC)*len(BC)
        count += 1
    print("Three-point triples up to input order", count)


def check_list(n, entries):
    # A direct small realization with one block for each permutation.
    t = len(entries)
    perms = list(permutations(range(t)))
    labels = []
    for i in range(1, 1 << t):
        X = frozenset([0])
        for j in range(t):
            if i >> j & 1:
                X = join(X, entries[j])
        labels.append(X)
    R = {}
    sizes = {}
    for i in range(1, 1 << t):
        blocks = []
        for perm in perms:
            mask = sum(1 << a for j, a in enumerate(perm) if i >> j & 1)
            blocks.append(labels[mask-1])
        rows = {sum(x << (n*j) for j, x in enumerate(row)) for row in product(*blocks)}
        R[i] = rows
        s = i.bit_count()
        assert sizes.setdefault(s, len(rows)) == len(rows)
        # The geometric-mean formula with all denominators cleared.
        order = [len(X) for j, X in enumerate(labels, 1) if j.bit_count() == s]
        assert len(rows)**len(order) == prod(order)**len(perms)
    for i in R:
        for j in R:
            assert join(R[i], R[j]) == R[i | j]
    D, E = sizes[1], sizes[2]
    assert D > E and max(sizes[s] for s in range(2, t+1)) == E
    F = set().union(*R.values())
    assert len(F) >= t*D-t*(t-1)//2*E
    for i in range(n):
        load = sum(Q(sum(x >> i & 1 for x in A), len(A)) for A in entries)
        for j in range(len(perms)):
            degree = lambda Z: sum(x >> (n*j+i) & 1 for x in Z)
            assert sum(degree(R[1 << u]) for u in range(t)) == D*load
            assert degree(F) <= D*load+2**t*E
    print("List length", t, "sizes by order", *sizes.values(), "distinct rows", len(F))


def projections():
    # On these examples use fixed-order entropy weights, most frequent first.
    # Store exp(|A| w_i) as a fraction. No numerical LP is used.
    count = 0
    for A in families(4):
        deg = [sum(x >> j & 1 for x in A) for j in range(4)]
        m = len(A)
        numerators = [1]*4
        parts = [A]
        for j in sorted(range(4), key=lambda j: -deg[j]):
            old = prod(len(B)**len(B) for B in parts)
            parts = [D for B in parts for bit in (0, 1)
                     if (D := [x for x in B if (x >> j & 1) == bit])]
            new = prod(len(B)**len(B) for B in parts)
            numerators[j] = Q(old, new)
        assert min(numerators) >= 1 and prod(numerators) == m**m
        for s in range(16):
            p = len({x & s for x in A})
            assert prod(x for j, x in enumerate(numerators) if s >> j & 1) <= p**m
            assert len(join(A, {15 ^ s})) == p
        assert prod(x**(2*d) for x, d in zip(numerators, deg)) >= m**(m*m)
        count += 1
    print("Four-point families with projection certificates", count)


triples()
check_list(2, [{0, 1, 3}, {0, 2}, {3}])
check_list(1, [{0, 1}, {0}, {1}, {1}])
projections()
print("PASS")
