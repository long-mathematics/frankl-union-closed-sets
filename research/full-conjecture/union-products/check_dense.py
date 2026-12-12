"""Exact small thresholds for dense component restrictions."""
from fractions import Fraction as Q
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")


def check(n, k):
    cost = Q(0)
    for t in range(1, k):
        m = n-t+1
        # Both complementary extensions must reach at least k full blocks.
        N = sum(comb(m, j) for j in range(k-t+1, n-k+1))
        assert N > 0
        a = Q(t*4**n, N*N)
        assert 2*a <= n-2*t
        cost += comb(n, t)*a
    # 6 cost/2^n <= (n/4)/(2^(n/4)-1).
    assert 2**n <= (1+Q(n*2**n, 24)/cost)**4
    for b, rates in [(2, (35, 33)), (3, (29, 27)), (4, (25, 23))]:
        total = Q(0)
        for d in range(k-1):
            m = n-d
            z = Q(rates[d], 100)
            assert z**(4*m)*2**((4+b)*n) <= 1
            U = sum(Q(comb(m, j), comb(j+d, d))*z**j
                    for j in range(k-d, m+1))
            total += (n-d)/U
        assert 24*total <= (b-1)*n


for k, first in [(2, 12), (3, 21)]:
    for n in range(first, 103):
        check(n, k)
    print("k", k, "n", first, "through 102 passed")

assert 33**20 < 2*32**20
assert 6**31 > 5**31 * 2**8
assert 5**31 > 2**64
print("Large n constants passed")
