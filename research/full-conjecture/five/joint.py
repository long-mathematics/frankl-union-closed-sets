"""Certificates for one D2 or P2 and any disjoint isolated triple.

D2 is labelled (7, 11, 112), P2 is (7, 28, 224).  Number the five slots
by their traces on the intersecting pair.  P2 requires all five singletons,
D2 requires all four and has one completely arbitrary slot left.
The isolated triple requires all three singleton masks on its own support.
The two independent relabelings preserve the designated triple system.
"""
from itertools import permutations, product


def maps(n, edges):
    for p in permutations(range(n)):
        perm = tuple(sum(1 << p[j] for j in range(n) if mask >> j & 1)
                     for mask in range(1 << n))
        if {perm[t] for t in edges} == set(edges):
            yield perm


def joint(n):
    assert n in (4, 5)
    left = tuple(maps(n, (7, 11 if n == 4 else 28)))
    right = tuple(maps(3, (7,)))
    assert len(left) == (4 if n == 4 else 8) and len(right) == 6
    isolated = {min(tuple(f[x] for x in word) for f in right)
                for word in product(range(8), repeat=5)
                if {1, 2, 4} <= set(word)}
    assert len(isolated) == 425
    candidates = set()
    for word in isolated:
        for last in (range(16) if n == 4 else (16,)):
            pair = (1, 2, 4, 8, last)
            canonical = min(tuple(sorted(a[x] | (b[y] << n)
                                         for x, y in zip(pair, word)))
                            for a in left for b in right)
            candidates.add(canonical)
    assert len(candidates) == (1771 if n == 4 else 77)
    for extra in sorted(candidates):
        if n == 5:
            price = (3, 0, 30, 0, 0, 16, 17, 12)
        elif extra == (1, 4, 18, 36, 72):
            price = (4, 2, 2, 0, 1, 1, 2)
        else:
            price = (10, 10, 10, 10, 11, 4, 5)
        yield extra, price


if __name__ == "__main__":
    for size in (4, 5):
        for extra, price in joint(size):
            print(size+3, *extra, *price)
