"""Check small tournaments and their actual union closures using integer sets."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")


def tournament(a, choices):
    k = 2**a - 1
    groups = [[] for _ in range(k)]
    index = 0
    for x, y in combinations(range(1, k+1), 2):
        z = x ^ y
        if z < y:
            continue
        i, j, l = x-1, y-1, z-1
        if choices >> index & 1:
            i, j = j, i
        groups[i].append(j)
        groups[j].append(l)
        groups[l].append(i)
        index += 1
    out = [set(g) for g in groups]
    assert index * 3 == comb(k, 2)
    assert all(len(g) == k//2 for g in out)
    assert all((x in out[y]) != (y in out[x]) for x, y in combinations(range(k), 2))
    r = 2*a
    if 2*r <= k:
        # Search all possible sources of a one-way cut, pruning common targets.
        def visit(first, candidates, left):
            if len(candidates) < r:
                return
            assert left > 0
            for i in range(first, k-left+1):
                visit(i+1, candidates & out[i], left-1)
        visit(0, set(range(k)), r)
    return out


def test(a, choices, n):
    out = tournament(a, choices)
    k = len(out)
    blocks = [((1 << n)-1) << (n*i) for i in range(k)]
    gens = [(blocks[i] ^ (1 << (i*n+b))) | sum(blocks[t] for t in out[i])
            for i in range(k) for b in range(n)]
    assert len(set(gens)) == k*n
    rows = {0}
    for g in gens:
        rows |= {x | g for x in rows}
    m = len(rows)
    assert k*n+1 < m <= (1+k*n)*sum(comb(k, j) for j in range(4*a))
    assert (1 << (k*n))-1 in rows
    for x in rows:
        assert sum(0 < x & b < b for b in blocks) <= 1
        assert all((x & b).bit_count() in (0, n-1, n) for b in blocks)
    # Every chain can be refined by individual generator additions.
    rank = {0: 0}
    for x in sorted(rows):
        for g in gens:
            y = x | g
            assert y in rows
            if y != x:
                rank[y] = max(rank.get(y, 0), 1+rank[x])
    h = max(rank.values())
    assert h <= 8*a-2
    if a <= 3:
        chains = {}
        for x in sorted(rows):
            chains[x] = max((v+1 for y, v in chains.items() if x | y == x), default=0)
        assert rank == chains

    p0 = F(1, 2) + F(1, 2*k) - F(1, k*n)
    eps = F(1, 4*k*k)
    freqs = []
    for j in range(k*n):
        assert F(sum(x >> j & 1 for x in gens), len(gens)) == p0
        u = F(sum(x >> j & 1 for x in rows), m)
        freqs.append(u)
        assert (1-eps)*(1-F(1,k))*p0 + eps*u < F(1, 2)
    assert sum(freqs) > F(k*n, 2)
    return m, h, max(freqs)


orientations = {4: 0x43c6da5d7, 5: 0x391ce375bc8fbbcbde5c0994164d8399f767c45}
for a, n in [(2, 3), (3, 3), (4, 3), (5, 3)]:
    count = 2**(comb(2**a-1, 2)//3) if a <= 3 else 1
    results = Counter(test(a, bits if a <= 3 else orientations[a], n)
                      for bits in range(count))
    print("k", 2**a-1, "block size", n, "orientations", count)
    for (m, h, p), freq in sorted(results.items()):
        print("  instances", freq, "members", m, "height", h, "max uniform frequency", p)
