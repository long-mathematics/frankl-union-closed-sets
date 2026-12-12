"""Check deletion of pair rows and the local completion budget."""
from collections import Counter
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions")


def bits(t):
    while t:
        yield t & -t
        t ^= t & -t


def closed(g):
    return all(x | y in g for x, y in combinations(g, 2))


def basis(g):
    return g-{0}-{x | y for x, y in combinations(g, 2) if x | y not in (x, y)}


def closure(g):
    h = {0}
    for x in g:
        h |= {x | y for y in h}
    return h


def holes(g, t):
    f = {}
    for x in g:
        f.setdefault(x & ~t, set()).add(x & t)
    result = {}
    for k, v in f.items():
        u = 0
        for z in v:
            u |= z
        if len(v) < 1 << u.bit_count():
            result[k] = u
    return result


counts = Counter()


def check(g, t, all_prefixes):
    pairs = [a | b for a, b in combinations(bits(t), 2)]
    lists = []
    generators = basis(g)
    for m in pairs:
        a, b = bits(m)
        l = {x for x in g if x & t == a}
        r = {x for x in g if x & t == b}
        products = {x | y for x in l for y in r}
        rest = {x for x in g if x & t == m}-products
        assert bool(rest) == any(x & t == m for x in generators)
        lists.append(sorted(rest, key=lambda z: (z.bit_count(), z)))
    ranges = [range(len(z)+1) if all_prefixes else range(min(len(z), 2)+1)
              for z in lists]
    for sizes in product(*ranges):
        remove = {x for i, z in enumerate(lists) for x in z[:sizes[i]]}
        if not remove:
            continue
        new = g-remove
        assert closed(new)
        counts["prefixes"] += 1
        if sorted(sizes) not in ([0, 1, 1], [0, 2, 2]):
            continue
        a, = [v for v in bits(t) if all(x & v for x in remove)]
        for i in bits(t):
            delta = sum(1 if x & i else -1 for x in remove)
            assert delta == (len(remove) if i == a else 0)
        if len(remove) != 2 or list(sizes) != list(map(len, lists)):
            continue
        if any(x & t == t for x in basis(new)):
            counts["joint"] += 1
            continue
        assert all((x & t).bit_count() <= 1 for x in basis(new))
        if all(not all(any(x & t == i and (x & ~t) | b == b for x in g)
                       for i in bits(t)) or b in g
               for b in {x & ~t for x in g}):
            assert all(u != t for u in holes(new, t).values())
            counts["reduced"] += 1


for mask in range(1, 1 << 15):
    g = {0} | {x+1 for x in range(15) if mask >> x & 1}
    if closed(g):
        for missing in (1, 2, 4, 8):
            check(g, 15 ^ missing, True)
print("All four-point systems, all prefixes:", sorted(counts.items()))
counts.clear()
rng = Random(91247)
for _ in range(1000):
    g = closure([rng.randrange(1, 64) for _ in range(10)])
    check(g, 7, False)
print("1000 seeded systems, prefixes through two:", sorted(counts.items()))
assert counts["joint"] > 0
counts.clear()
# The two exceptional rows unite at a full upper base.
check(closure([24, 25, 26, 28, 11, 21]), 7, True)
# Also allow an intermediate singleton witness and a defective layer.
check(closure([24, 25, 26, 28, 11, 21, 9]), 7, True)
assert counts["reduced"] >= 1
print("Explicit upper-cube examples:", sorted(counts.items()))
for k in range(1, 10):
    for l in range(1, k+1):
        for j in range(l):
            largest = 2**l-2**j
            assert largest+2**j-1 <= 2**l-1
            assert 2**l-largest >= 2**j
print("Local completion budget arithmetic through nine marks passed")

# Removing an initial segment of one singleton trace and of its opposite pair.
balanced = Counter()


def mixed(g, t):
    sg = {i: sorted((x for x in g if x & t == i),
                    key=lambda x: (x.bit_count(), x)) for i in bits(t)}
    for b in bits(t):
        a, c = bits(t ^ b)
        pair = sorted({x for x in g if x & t == a | c} -
                      {x | y for x in sg[a] for y in sg[c]},
                      key=lambda x: (x.bit_count(), x))
        for s in range(1, min(len(pair), len(sg[b]), 2)+1):
            h = g-set(pair[:s])-set(sg[b][:s])
            assert closed(h) and len(h) == len(g)-2*s
            assert all(sum(bool(x & i) for x in g-h) == s for i in bits(t))
            j = {x & t for x in basis(h)}
            assert ((a | c) in j) == (s < len(pair))
            if not any(y.bit_count() > 1 for y in j):
                for B, u in holes(h, t).items():
                    if u == t:
                        # The full-activation condition must have failed already.
                        assert B not in g
            balanced[s] += 1


for mask in range(1, 1 << 15):
    g = {0} | {x+1 for x in range(15) if mask >> x & 1}
    if closed(g):
        for missing in (1, 2, 4, 8):
            mixed(g, 15 ^ missing)
print("Balanced deletion tests on four points:", sorted(balanced.items()))
