"""Rational replay of overlapping couplings on squares and selected longer cycles."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions.")

two = run_path(str(Path(__file__).with_name("check.py")))
H, kind, order = (two[s] for s in ("H", "kind", "order"))
linear, nonnegative, weight = (two[s] for s in ("linear", "nonnegative", "weight"))


@lru_cache(None)
def omission(law, bit):
    return 1-two["p"](law, bit)


def next_order(x, left, right):
    if kind(x) == "diagonal":
        return 1 if left >= right else 2
    return order(x)


def orient(laws):
    n = len(laws)
    # Costs at the left and right points of each edge from the other law.
    opp = [(omission(laws[j-1], 2), omission(laws[(j+1) % n], 1)) for j in range(n)]
    directions = [next_order(x, *p) for x, p in zip(laws, opp)]
    name = "acyclic"
    if len(set(directions)) == 1:
        if any(kind(x) == "chain" for x in laws):
            name = "cyclic with chain"
        else:
            name = "reoriented"
            for i, (left, right) in enumerate(opp):
                if (left <= right if directions[i] == 1 else right <= left):
                    directions[i] = 3-directions[i]
                    break
            assert len(set(directions)) > 1
    return name, directions, opp


@lru_cache(None)
def options(x, i):
    # Each pair state selects one interval on each endpoint's uniform.
    j = 3-i
    result = []
    for z, mass in enumerate(x):
        if not mass:
            continue
        pr = {i: omission(x, i),
              j: 1-two["conditional"](x, i, int(bool(i & z)))}
        intervals = tuple((pr[k], 1) if k & z else (0, pr[k]) for k in (1, 2))
        assert (intervals[0][1]-intervals[0][0])*(intervals[1][1]-intervals[1][0]) == mass
        result.append((z, *intervals))
    return tuple(result)


def overlap(a, b):
    return max(0, min(a[1], b[1])-max(a[0], b[0]))


def check(laws):
    n = len(laws)
    assert n >= 4 and n % 2 == 0
    name, directions, opp = orient(laws)
    charges = linear(*[(p[j-1], weight(x, j)) for x, p in zip(laws, opp) for j in (1, 2)])
    output = defaultdict(Q)
    sides = [defaultdict(Q), defaultdict(Q)]
    for states in product(*(options(x, i) for x, i in zip(laws, directions))):
        prob = Q(1)
        z = 0
        for i, (a, l, _) in enumerate(states):
            prob *= overlap(states[i-1][2], l)
            if not prob:
                break
            if a & 1 or states[i-1][0] & 2:
                z |= 1 << i
        if not prob:
            continue
        output[z] += prob
        for side in range(2):
            sides[side][tuple(a[0] for a in states[side::2])] += prob
    assert sum(output.values()) == 1
    for side in range(2):
        for key, mass in sides[side].items():
            expected = Q(1)
            for x, z in zip(laws[side::2], key):
                expected *= x[z]
            assert mass == expected
    excess = linear((1, H(tuple(sorted(output.values())))), (-1, charges))
    return name, nonnegative(excess)


def as_law(a):
    return tuple(Q(x, sum(a)) for x in a)


# Ordered so point 1 may be read first on every entry before reflection.
grid = tuple(map(as_law, [(1, 1, 0, 1), (1, 1, 0, 4), (0, 1, 2, 3),
                          (1, 1, 2, 2), (1, 1, 1, 1), (1, 0, 0, 1)]))
assert all(order(x) == 1 for x in grid)


def reflect(x):
    return (x[0], x[2], x[1], x[3])


cases = set()
for laws in product(grid, repeat=4):
    for mask in (0, 1, 3, 5, 15):
        cases.add(tuple(reflect(x) if mask >> i & 1 else x for i, x in enumerate(laws)))
counts = Counter(check(laws) for laws in cases)
print("Distinct squares", len(cases))
for name in sorted(set(key for key, _ in counts)):
    print(name, "equal", counts[name, "equal"], "strict", counts[name, "strict"])
for n in (6, 8):
    for j in range(len(grid)):
        check(tuple(grid[(i+j) % len(grid)] for i in range(n)))
    print("Length", n, "additional cycles", len(grid))
