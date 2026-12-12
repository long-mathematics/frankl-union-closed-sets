"""Exact local checks for three marked columns. Only the standard library is used."""
from collections import Counter
from itertools import combinations, permutations
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

BITS = (1, 2, 4)
T = 7
# Each digit denotes a trace mask.  A row lists holes, deletions, remaining
# weak columns, and the minimum guarantee on the other marked deficits.
TABLE = """
0        -    0 1
03       3    0 1
035      35   0 1
0356     *    0 1
01       -    1 2
013      3    1 2
016      -    0 1
0135     35   1 2
0136     3    0 1
01356    *    0 1
012      -    0 1
0123     -    2 4
0125     -    1 2
01235    5    2 4
01256    -    0 1
012356   56   2 4
0124     -    0 2
01243    -    0 1
012435   -    1 2
0124356  -    0 1
"""
# * skips completion and deletes the three pair generators.
def rename(x, perm):
    return sum(j for i, j in zip(BITS, perm) if i & x)


def delta(added, removed):
    return tuple(sum(1 if not i & x else -1 for x in added)
                 - sum(1 if not i & x else -1 for x in removed) for i in BITS)


def closure(rows):
    out = {0}
    for x in rows:
        out |= {y | x for y in out}
    return out


def generators(g):
    return g - {0} - {x | y for x, y in combinations(g, 2) if x | y not in (x, y)}


def closed(g):
    return all(x | y in g for x, y in combinations(g, 2))


def check_table():
    lookup = {}
    costs = Counter()
    for line in TABLE.strip().splitlines():
        d, r, j, gain = line.split()
        skip = r == "*"
        d = frozenset(map(int, d))
        r = set(map(int, "356" if skip else r.strip("-")))
        # Irreducibility in D suffices because D is a lower ideal in K.
        assert r <= generators(d)
        added = set() if skip else d
        v = delta(added, r)
        j = int(j)
        assert min(v) >= 0 and v.count(0) == j <= 2
        assert min(x for x in v if x) == int(gain) >= 2**j, (d, r, v)
        edits = len(added) + len(r) + 2**j - 1
        growth = len(added) - len(r) + 2**j - 1
        assert edits <= 11 and growth <= 7
        costs[edits] += 1
        seen = set()
        for p in permutations(BITS):
            key = frozenset(rename(x, p) for x in d)
            if key not in seen:
                assert key not in lookup
                lookup[key] = (skip, {rename(x, p) for x in r})
                seen.add(key)
    assert set(lookup) == {frozenset([0] + [i+1 for i in range(6) if n >> i & 1])
                           for n in range(64)}
    print("Missing-trace masks:", len(lookup), "orbits:", sum(costs.values()))
    print("Orbit counts by edit bound:", sorted(costs.items()))
    return lookup


actions = check_table()


def deficits(g):
    return tuple(len(g)-2*sum(bool(x & i) for x in g) for i in BITS)


def check(g, counts):
    assert 0 in g and closed(g)
    layers = {}
    for x in g:
        layers.setdefault(x & ~T, set()).add(x & T)
    basis = generators(g)
    counts["families"] += 1
    for b, l in layers.items():
        k = {x & T for x in g if (x & ~T) | b == b}
        assert closed(k) and 0 in k
        assert all(x | y in l for x in l for y in k)
        if b in g:
            assert l == k
            continue
        if any(b != c and b | c == c and c not in g for c in layers):
            continue
        d = k - l
        assert all(x in d for y in d for x in k if x | y == y)
        assert generators(d) == generators(k) & d
        skip, traces = actions[frozenset(d)]
        added = set() if skip else {b | x for x in d}
        h = g | added
        assert closed(h)
        removed = set()
        for t in traces:
            candidates = [x for x in basis if x & T == t and (x & ~T) | b == b]
            assert candidates
            assert all(x & ~T != b and x in generators(h) for x in candidates)
            removed.add(min(candidates))
        f = h - removed
        assert closed(f) and 0 in f
        assert len(f) == len(g)+len(added)-len(removed)
        assert tuple(y-x for x, y in zip(deficits(g), deficits(f))) == delta(
            [x & T for x in added], traces)
        counts["steps"] += 1
        if removed:
            counts["with deletions"] += 1
    if all(b in g for b in layers):
        counts["all neutral"] += 1
        # The isolated mark has a nonnegative deficit, with equality
        # precisely for a cube factor.
        for i in BITS:
            if any(x & i and (x & T) != i for x in basis):
                continue
            assert all(x ^ i in g for x in g if x & i)
            assert 2*sum(bool(x & i) for x in g) != len(g) or all(
                x ^ i in g for x in g)


# Every hole mask occurs over the upper base 24. Proper witnesses for
# D live at 8. All unions with the upper layer stay there.
counts = Counter()
for d in actions:
    k = closure(d | {T})
    g = {0} | {8 | t for t in closure(d)} | {24 | t for t in k - d}
    assert {x & T for x in g} - {x & T for x in g if x & ~T == 24} == d
    check(g, counts)
assert counts["steps"] == 64
print("Explicit realizations:", sorted(counts.items()))

counts.clear()
for n in range(1 << 15):
    g = {0} | {i+1 for i in range(15) if n >> i & 1}
    if closed(g):
        check(g, counts)
print("All labelled four-point systems including empty:", sorted(counts.items()))
counts.clear()
rng = Random(92751)
for _ in range(2000):
    check(closure(rng.sample(range(1, 128), 10)), counts)
print("Seeded seven-point systems:", sorted(counts.items()))
