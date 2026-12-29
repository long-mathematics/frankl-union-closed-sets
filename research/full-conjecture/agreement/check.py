"""Verify the local steps on all labelled families with bottom and top up to n=4."""
from itertools import combinations


def check(value):
    if not value:
        raise ValueError("local agreement check failed")


def degree(rows, x):
    return sum(bool(a & x) for a in rows)


def closed(rows):
    return all(a | b in rows for a, b in combinations(rows, 2))


def deficit(rows, s):
    return sum((a & s == 0) - (a & s == s) for a in rows)


def inspect(rows, s, bits, counts):
    g = {a for a in rows if a & s in (0, s)}
    d = deficit(rows, s)
    outside = [x for x in bits if not x & s]
    check(closed(g))
    counts[0] += 1
    for z in outside:
        check(2*deficit(rows, s | z) == d + len(g) - 2*degree(g, z))
        if s.bit_count() == 2:
            x, y = [i for i in bits if i & s]
            moment = sum((2*bool(a & x)-1)*(2*bool(a & y)-1)*(2*bool(a & z)-1)
                         for a in rows)
            check(moment == deficit(rows, z)+2*(2*degree(g, z)-len(g)))
    winners = [z for z in outside if 2*degree(g, z) >= len(g)]
    if d > 0:
        check(any(2*deficit(rows, s | z) <= d for z in winners))
        counts[1] += 1
    if d == 0 and len(g) > 2:
        check(any(deficit(rows, s | z) <= 0 and
                  any(bool(a & z) != bool(a & s) for a in g) for z in winners))
        counts[2] += 1
    if d != 1:
        return
    for z in winners:
        if not deficit(rows, s | z):
            test_products(g, s, z, outside, counts)


def test_products(g, s, z, outside, counts):
    # Relax uniqueness so the conditional proof steps have actual examples.
    basis = [a for a in g if a & z and closed(g - {a})]
    if len(basis) == 1:
        check(z in g or any(basis[0] & w and degree(g, w) >= degree(g, z)
                            for w in outside if w != z))
    if not any(a & s for a in basis):
        left = {a for a in g if a & s and not a & z}
        right = {a for a in g if a & z and not a & s}
        check({a for a in g if a & z and a & s} == {a | b for a in left for b in right})
        check((len(left)+1)**2 >= len(g)//2+1)
        counts[3] += 1
    for a, b in combinations(basis, 2):
        if len(g) >= 5 and (a | b) & s:
            check(closed(g-{a, b}))
            check(any(2*degree(g-{a, b}, w) >= len(g)-2
                      for w in outside if w != z))
            counts[4] += 1


counts = [0]*5
for n in range(2, 5):
    top = (1 << n)-1
    bits = [1 << i for i in range(n)]
    for mask in range(1 << (top-1)):
        rows = {0, top} | {i+1 for i in range(top-1) if mask >> i & 1}
        if closed(rows):
            for s in range(1, top):
                if s.bit_count() >= 2:
                    inspect(rows, s, bits, counts)
print("Groups, positive, zero nonterminal, products, deletion pairs:", counts)
