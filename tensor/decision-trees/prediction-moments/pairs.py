"""Exact local tests of both logarithmic cost vectors on the two-bit cube."""
from itertools import combinations
from math import prod
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Enable assertions")


def test():
    # Entries are 2^(2*cost).
    rules = ((4, 4, 4, 1024), (1, 48, 48, Fraction(256, 9)))
    tight = [0, 0]
    passed = 0
    for bits in range(1, 16):
        h = [x for x in range(4) if bits >> x & 1]
        if not all(x | y in h for x, y in combinations(h, 2)):
            continue
        counts = [max((x for x in h if x & y == x), default=-1)
                  for y in range(4)]
        threshold = prod(Fraction(4, counts.count(x))**2 for x in h)
        for i, rule in enumerate(rules):
            value = prod(rule[x] for x in h)
            assert value >= threshold, (h, rule)
            tight[i] += value == threshold
        passed += 1
    print("Two-bit families =", passed, "tight counts =", tight)
    assert passed == 13


if __name__ == "__main__":
    test()
