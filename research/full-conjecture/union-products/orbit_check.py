"""Separate check of the counts in overlap.cpp by Burnside's lemma."""
from fractions import Fraction
from functools import cache
from itertools import permutations
from math import factorial


def cycles(perm):
    remain = set(range(1, (1 << len(perm))-1))
    out = []
    while remain:
        x = min(remain)
        row = []
        while x in remain:
            row.append(x)
            remain.remove(x)
            x = sum(1 << p for i, p in enumerate(perm) if x >> i & 1)
        out.append(row)
    return out


def minimal(clauses):
    # Hitting a subset suffices to hit each superset.
    out = []
    for x in sorted(set(clauses), key=lambda z: (z.bit_count(), z)):
        if not any(x & y == y for y in out):
            out.append(x)
    return tuple(out)


@cache
def probability(clauses):
    # Select each orbit independently with probability 1/2.
    if not clauses:
        return Fraction(1)
    a, *b = clauses
    if not a:
        return Fraction(0)
    # Hit all remaining clauses, minus hitting them while missing a.
    return (probability(tuple(b))
            - probability(minimal(x & ~a for x in b)) / (1 << a.bit_count()))


def fixed(perm):
    orbits = cycles(perm)
    full = (1 << len(perm))-1

    def clause(test):
        return sum(1 << j for j, seq in enumerate(orbits)
                   if any(test(i) for i in seq))

    # Some incidence mask must cross each cut.
    clauses = [clause(lambda i: i & x and i & ~x) for x in range(1, full)]
    # Each single generator must differ from every union omitting it.
    for t in range(len(perm)):
        for s in range(full):
            if not (s >> t & 1):
                clauses.append(clause(lambda i: bool(i & s) != bool(i >> t & 1)))
    return probability(minimal(clauses)) * (1 << len(orbits))


for g in range(2, 6):
    labeled = fixed(tuple(range(g)))
    total = sum(fixed(p) for p in permutations(range(g))) / factorial(g)
    print("Generators", g, "labeled", labeled, "patterns", total)
