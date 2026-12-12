"""Three half-frequency points. Tests the descent rules in three.md."""
from collections import Counter
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions")


def union_closure(xs):
    rows = {0}
    for x in xs:
        rows |= {x | y for y in rows}
    return rows


def closed(rows):
    return all(x | y in rows for x, y in combinations(rows, 2))


def top(rows):
    r = 0
    for x in rows:
        r |= x
    return r


def deficit(rows, i):
    return len(rows) - 2*sum(bool(i & x) for x in rows)


def order(x):
    return x.bit_count(), x


stats = Counter()


def descent(g, a, b, c):
    all_points = top(g)
    t = a | b | c
    assert t & all_points == t
    assert not any(x & t == a for x in g)
    sides = {i: sorted((x for x in g if x & t == (a | i)), key=order)
             for i in (b, c)}
    if min(map(len, sides.values())) == 1:
        if len(sides[b]) != 1:
            b, c = c, b
        left, = sides[b]
        right, = [x for x in g if x & c and not x & a]
        assert right & b
        rem = g-{left, right}
        assert closed(rem) and all(bool(i & a) == bool(i & c) for i in rem)
        j = min((x for x in rem if x & a), key=order)
        out = rem-{j}
        stats["single"] += 1
    else:
        assert min(map(len, sides.values())) >= 2
        M = all_points ^ b ^ c
        chosen = {M, M | b, M | c}
        assert M not in g
        new = chosen - g
        gone = set()
        for i in (b, c):
            k = 1 + int(M | i not in g)
            gone.update(sides[i][:k])
            assert M | i not in gone
        out = (g | new)-gone
        assert len(out) == len(g)-1 and len(gone) == len(new)+1
        stats[len(new)] += 1
    assert closed(out)
    for i in (a, b, c):
        assert deficit(out, i) > deficit(g, i)
    for j in range(all_points.bit_length()):
        i = 1 << j
        if i & all_points and not i & t:
            assert deficit(out, i) >= deficit(g, i)-7


# Main prefix rule does not require equality of frequencies.
def test(g, a, b, c):
    t = a | b | c
    if any(x & t == a for x in g):
        return
    p, q = (sum(x & t == a | i for x in g) for i in (b, c))
    if min(p, q) >= 2 or (min(p, q) == 1 and
                         all(deficit(g, i) == 0 for i in (a, b, c))):
        descent(g, a, b, c)


count = 0
for mask in range(1, 1 << 15):
    g = {0} | {x+1 for x in range(15) if (mask >> x) & 1}
    if not closed(g):
        continue
    count += 1
    for a in (1, 2, 4, 8):
        for b, c in combinations(sorted({1, 2, 4, 8}-{a}), 2):
            test(g, a, b, c)
print("Four-point closed families including empty and some nonempty row:", count)
print("Tested descents:", sorted((str(k), v) for k, v in stats.items()))

# Exercise all three possible sizes of the top completion.
stats.clear()
for B, C in product((0, 16), repeat=2):
    g = union_closure([3 | B, 11 | B, 5 | C, 13 | C, 31])
    test(g, 1, 2, 4)
assert set(stats) == {1, 2, 3}
print("Explicit completions by number of inserted rows:", sorted(stats.items()))
rng = Random(3421)
stats.clear()
for _ in range(1000):
    g = union_closure(rng.choice([0, 2, 3, 4, 5, 6, 7]) | (8*rng.randrange(16))
                      for _ in range(rng.randrange(5, 16)))
    test(g, 1, 2, 4)
print("Seeded descents by number of inserted rows:", sorted(stats.items()))

# Costs at a maximal base with all individual marks available.
counts = Counter()
for mask in range(128, 255):
    present = {x for x in range(8) if (mask >> x) & 1}
    if not all(x | i in present for x in present for i in (1, 2, 4)):
        continue
    new = set(range(8))-present
    k = sum(deficit(new, i) == 0 for i in (1, 2, 4))
    assert k < 3 and len(new) <= 8-2**k
    assert all(deficit(new, i) == 0 or deficit(new, i) >= 2**k
               for i in (1, 2, 4))
    counts[k] += 1
print("Proper nonempty up-sets by unchanged mark count:", sorted(counts.items()))
