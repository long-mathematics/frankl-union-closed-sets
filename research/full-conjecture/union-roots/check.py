"""Rational checks for entrywise powers and i.i.d. union roots. Python 3.10+."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations

if not __debug__:
    raise RuntimeError("Use a Python interpreter with assertions enabled.")


@lru_cache(None)
def root(x, u=1, v=2):
    """Enclose x**(u/v) by bisection, with x an integer >= 1."""
    assert x >= 1 and 0 < u <= v
    lo, hi = Q(1), Q(x)
    for _ in range(48):
        m = (lo+hi)/2
        if m**v <= x**u:
            lo = m
        else:
            hi = m
    assert lo**v <= x**u <= hi**v
    return lo, hi


def exponent():
    # Opposite signs of 2*4**t - 2**t - 7**t at 1/3 and 7/20.
    assert 2*root(4, 1, 3)[0] > root(2, 1, 3)[1]+root(7, 1, 3)[1]
    assert 2*root(4, 7, 20)[1] < root(2, 7, 20)[0]+root(7, 7, 20)[0]
    assert root(4, 7, 20)[0]+root(2, 7, 20)[0]-1 > root(6, 7, 20)[1]
    r = root(2)[0]-1
    assert 1+3*r > root(5)[1]
    assert root(5)[0]+r > root(7)[1]
    assert root(6)[0]+r*root(3)[0] > root(10)[1]
    assert 4*(2-root(2)[0])**3 < 1
    print("Threshold bracket 1/3 to 7/20 and split inequalities passed")


def small(d):
    """All proper lower families with full support, at least two nonfaces."""
    free = [i for i in range(1, (1 << d)-1) if i.bit_count() >= 2]
    fixed = {0} | {1 << i for i in range(d)}
    count, passed, positive, fail = 0, 0, set(), []
    lo, hi = (x-1 for x in root(2))
    for k in range(len(free)):
        for extra in combinations(free, k):
            D = fixed.union(extra)
            if not all(i ^ (1 << j) in D for i in D for j in range(d) if i >> j & 1):
                continue
            count += 1
            size = len(D)+1
            if sum(hi**i.bit_count() for i in D) < root(size)[0]:
                passed += 1
                positive.add(size)
            else:
                gap = sum(lo**i.bit_count() for i in D)-root(size)[1]
                assert gap > 0
                fail.append(gap)
    assert positive == ({6, 7} if d == 3 else set())
    if d == 4:
        assert min(fail) > Q(1, 40)
    print("Atoms", d, "lower families", count, "positive square cases", passed,
          "sizes", sorted(positive))


def examples():
    # Two different three-generator closures, including the empty union.
    for atoms, size in (((3, 6, 13), 6), ((5, 10, 12), 7)):
        F = {0}
        for a in atoms:
            F |= {x | a for x in F}
        assert len(F) == size
        assert all((a | b) != a for a in atoms for b in atoms if a != b)
        assert any(all(a & (1 << i) == 0 or sum(b >> i & 1 for b in atoms) > 1
                       for i in range(4)) for a in atoms)
        for k in (2, 3):
            C = {}
            for x in sorted(F):
                below = [y for y in C if (y | x) == x]
                l, r = root(len(below)+1, 1, k)
                C[x] = (l-sum(C[y][1] for y in below), r-sum(C[y][0] for y in below))
            assert all(C[x][0] > 0 for x in F if x != 15)
            assert C[15][0] > 0 if k == 2 else C[15][1] < 0
        print("Example", atoms, "unions", sorted(F), "square yes, cube no")


if __name__ == "__main__":
    exponent()
    small(3)
    small(4)
    examples()
