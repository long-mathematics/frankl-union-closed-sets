"""Exact arithmetic and small relative-interval checks for Sections 12 and 13.
Run python3 checks_bounds.py without -O. Uses only the standard library.
"""
from fractions import Fraction as F
from itertools import combinations
from functools import reduce
from operator import and_
from math import comb

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def constants():
    s = F(29, 8)
    assert (s - 3) * (s - 2) == F(65, 64)
    assert 48 * F(4, 7)**3 / 2 > s
    assert s + 1 <= 5
    assert 8 * 10 - 14 - 6 >= 6 * 10
    for n in range(96, 224):
        k = max(3, n // 48)
        bound = k * (n - 24*(k+1))
        assert bound <= 2*n-28
        theta = max(7, F(n, 16))
        assert 1 + (n - theta)*(n - theta - 1)/2 + 5*n >= 10*n
    for n in range(144, 144 + 3*48):
        k = n // 48
        r = F(n, 48) - k
        bound = k * (n - 24*(k+1))
        assert bound == F(n*(n-48), 96) + 24*r*(1-r)
        assert 0 <= 24*r*(1-r) <= 6
    a = F(63, 2048) - F(1, 96)
    b = F(-321, 64) + F(48, 96)
    assert a > 0 and 2*a*224 + b > 0 and a*224**2+b*224 - 6 > 0
    assert F(1, 16) - F(1, 2*16**2) == F(31, 512)
    assert 5 + F(1, 32) == F(161, 32)
    print('Section 12 arithmetic passed. Small n from 96 to 223, all 48 rounding residues,')
    print('positive quadratic difference and derivative at 224, and projection constants.')


def relative():
    pts = (1, 2, 4, 8)
    extra = [v for v in range(16) if v.bit_count() >= 2]
    assert len(extra) == 11
    count = equal = 0
    for mask in range(1 << len(extra)):
        rows = {0, *pts} | {x for j, x in enumerate(extra) if mask & (1 << j)}
        if any((x & y) not in rows for x, y in combinations(rows, 2)):
            continue
        rank = {0: 0}
        for x in sorted(rows - {0}):
            rank[x] = 1 + max(rank[y] for y in rank if x & y == y)
        if max(rank.values()) > 3:
            continue
        count += 1
        def close(x):
            above = [y for y in rows if y & x == x]
            return reduce(and_, above) if above else None
        short = {0, *pts} | {close(i|j) for i, j in combinations(pts, 2)}
        short.discard(None)
        q = sum(x.bit_count() for x in rows)
        b2 = sum(4 - x.bit_count() for x in short)
        defined = sum(close(i|z) is not None for i in pts for z in short if not z&i)
        assert q <= defined <= b2
        if q == b2:
            equal += 1
            assert all(close(i|z) is not None for i in pts for z in short if not z&i)
            if 15 not in rows:
                assert all(x not in short for x in rows
                           if not any(x != y and x & y == x for y in rows))
    print(f'Section 13 relative count passed in all {count} admissible systems on four points.')
    print(f'Equality in the summed relative count occurred in {equal} of them.')
    print('The absolute lifting and exclusion of equality require the proof in the note.')


if __name__ == '__main__':
    constants()
    relative()
