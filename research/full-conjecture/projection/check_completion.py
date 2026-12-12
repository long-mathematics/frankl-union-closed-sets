"""Finite checks of the trace completion proof. Standard Python 3.10+."""
from collections import Counter
from functools import cache
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions")


def bits(s):
    while s:
        b = s & -s
        yield b
        s -= b


def masks(s):
    yield 0
    a = s
    while a:
        yield a
        a = (a-1) & s


def closure(xs):
    g = {0}
    for x in xs:
        g |= {x | y for y in g}
    return frozenset(g)


def closed(g):
    return all(x | y in g for x, y in combinations(g, 2))


def top(g):
    z = 0
    for x in g:
        z |= x
    return z


@cache
def basis(g):
    return frozenset(g-{0}-{x | y for x, y in combinations(g, 2)
                             if x | y not in (x, y)})


@cache
def height(g):
    ranks = {0: 0}
    for x in sorted(g-{0}):
        ranks[x] = 1+max(v for y, v in ranks.items() if y | x == x)
    return max(ranks.values())


def defect(g, t):
    f = {}
    for x in g:
        f.setdefault(x & ~t, set()).add(x & t)
    return {a: frozenset(masks(top(w)))-w for a, w in f.items()
            if len(w) < 1 << top(w).bit_count()}


def deficit(g, b):
    return len(g)-2*sum(bool(x & b) for x in g)


totals = Counter()


@cache
def check(g, t):
    assert closed(g) and 0 in g
    assert not t & ~top(g)
    assert all((x & t).bit_count() <= 1 for x in basis(g))
    totals[t.bit_count()] += 1
    if not t:
        return 0
    holes = defect(g, t)
    bound = 0
    for a, missing in holes.items():
        if any(a != b and a | b == b for b in holes):
            continue
        totals["steps"] += 1
        new = frozenset(a | b for b in missing)
        assert not g & new
        h = g | new
        assert closed(h)
        assert basis(h) <= basis(g) | {a}
        assert all(not b or all(b ^ i in missing for i in bits(b))
                   for b in missing)
        left = sum(i for i in bits(t) if deficit(new, i) == 0)
        q = 1 << left.bit_count()
        assert left != t
        assert len(new) % q == 0
        assert len(new) <= (1 << t.bit_count()) - q
        for i in bits(left):
            assert all(b ^ i in missing for b in missing)
        assert all(deficit(new, i) >= q for i in bits(t ^ left))
        # The first newly inserted row of a chain can have a nonempty trace.
        above = frozenset(x & ~(a | t) for x in g if x & a == a)
        size = height(g)
        for y in new:
            lower = frozenset(x for x in g if x | y == y)
            size = max(size, height(lower)+1+height(above)+(t & ~y).bit_count())
        assert height(h) == size
        assert size <= height(g)+t.bit_count()
        bound = max(bound, len(new) + check(h, left))
    assert bound < (1 << t.bit_count())
    if not holes:
        for i in bits(t):
            assert deficit(g, i) >= 0
            if deficit(g, i) == 0:
                assert all(x ^ i in g for x in g)
    return bound


groups = pairs = 0
for mask in range(1, 1 << 15):
    g = frozenset({0} | {x+1 for x in range(15) if mask >> x & 1})
    if not closed(g):
        continue
    groups += 1
    for t in masks(top(g)):
        if not t:
            continue
        if all((x & t).bit_count() <= 1 for x in basis(g)):
            pairs += 1
            check(g, t)
        elif t.bit_count() == 2:
            j = next(x for x in basis(g) if x & t == t)
            assert closed(g-{j})
            assert all(deficit(g-{j}, i) == deficit(g, i)+1 for i in bits(t))

print("Nontrivial closed families with empty member on [4]:", groups)
print("Nonempty mark choices with separated generators:", pairs)
print("Distinct completion steps including recursion:", totals["steps"])
print("State counts by number of marks:", [totals[i] for i in range(5)])

# Larger generator systems with partial availability, including tight budgets.
rng = Random(7352)
for k in range(1, 7):
    t = (1 << k)-1
    for _ in range(40):
        generators = [(rng.randrange(1, 8) << k) | (1 << i) for i in range(k)]
        generators += [(rng.randrange(1, 8) << k) | rng.choice([0, *bits(t)])
                       for _ in range(rng.randrange(7))]
        check(closure(generators), t)
print("240 seeded tests through six marks passed")
for k in range(1, 8):
    t = (1 << k)-1
    g = closure((1 << k) | i for i in bits(t))
    assert check(g, t) == 1
print("Missing empty trace tests through seven marks passed")
