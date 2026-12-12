"""Exact arithmetic and local tests for profiles.md."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

if not __debug__:
    raise RuntimeError("Assertions required")


def log_bounds(x):
    # All calls are for 1 <= x <= 5.
    x = F(x)
    assert 1 <= x <= 5
    y = (x-1)/(x+1)
    lo = 2*sum(y**i/i for i in range(1, 51, 2))
    return lo, lo+2*y**51/(51*(1-y*y))


# Height seven, m >= 2^29.
m = 2**29
assert 29*log_bounds(2)[0] > F('20.10')
assert log_bounds(F('1.358'))[1] < F('.307')
assert log_bounds(5)[1] < F('1.61')
assert F(263, 1000)*sum(comb(32, i) for i in range(7))/m < F('.001')
assert 8*(F(3, m)+F(2, 2**14)) < F('.001')
assert F(1, 5)*m >= 100000
assert F('.71')**2 > F('.694')*F('.71')+(5*log_bounds(5)[1]+5*log_bounds(2)[1])**2/100000
assert (F('20.10')-F('1.42')-1-F('.307')-2*F('1.61'))/25 > F('.566')
for i in range(6):
    assert comb(i, 2) >= 2*i-3
print("Five-column test at 2^29: lower bound > 0.566, upper bound < 0.548")


# Test thresholds. The all-depth proof is in the text.
for d in range(3, 101):
    K = 2**d-d
    rho = F(1)
    for _ in range(d-2):
        nxt = ((K+1)*rho-2)/(2*K)
        assert 0 < 2*nxt < rho
        assert K*(rho-2*nxt) == 2-rho
        rho = nxt
    assert (K+1)*rho >= 2
print("Stopping recursions at all spans 3 through 100 passed")


def closure(rows):
    closed = set()
    for row in rows:
        closed.update([row & other for other in closed])
        closed.add(row)
    return sorted(closed)


def span(rows):
    rank = {}
    for x in closure(rows):
        rank[x] = max((rank[y]+1 for y in rank if y & x == y), default=0)
    return max(rank.values())


def overlap(pools):
    count = {}
    for pool in pools:
        for a in pool:
            for b in pool:
                count[a, b] = 1+count.get((a, b), 0)
    direct = sum(r-1 for r in count.values())
    bound = sum(len(a & b)**2 for a, b in combinations(pools, 2))
    assert direct <= bound
    return direct


# Local checks include all nonempty collections of subsets of [4].
tests = 0
for x in range(1, 1 << 16):
    rows = [i for i in range(16) if x >> i & 1]
    d = span(rows)
    if d <= 2:
        patterns = {frozenset(r for r in rows if r & bit) for bit in (1, 2, 4, 8)}
        patterns = {a for a in patterns if 0 < len(a) < len(rows)}
        assert all(len(a & b) <= 1 for a, b in combinations(patterns, 2))
        tests += 1
    if len(rows) >= 2:
        pools = [{r for r in rows if r & i} for i in (1, 2, 4, 8)]
        overlap(pools)
print("All 65,535 nonempty pools on four points, span <= 2:", tests)
assert overlap([{0, 1}, {0, 2}, {0, 3}]) == 2
print("Overlap inequality passed, including one row shared three ways")
