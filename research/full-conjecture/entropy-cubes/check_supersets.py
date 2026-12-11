"""Exact checks of the projection and residual counting inequalities."""
from itertools import combinations
from functools import reduce
from operator import or_
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def max_degree(rows, bits):
    return max(sum(bool(x & i) for x in rows) for i in bits)


families = intervals = residual = 0
for n in range(1, 5):
    top = (1 << n)-1
    bits = [1 << i for i in range(n)]
    for mask in range(1 << top):
        F = {top} | {x for x in range(top) if mask >> x & 1}
        if any(x | y not in F for x, y in combinations(F, 2)):
            continue
        families += 1
        m = len(F)
        d = max_degree(F, bits)
        counts = {}
        for x in F:
            intervals += 1
            upper = {y for y in F if x | y == y}
            assert {y & ~x for y in F} == {y & ~x for y in upper}
            counts[x] = len(upper)
        assert prod(counts.values()) >= m**(m-d)
        if d == m or len({frozenset(x for x in F if x & i) for i in bits}) != n:
            continue
        shell = {top} | {reduce(or_, (x for x in F if not x & i)) for i in bits}
        assert shell <= F and len(shell) == n+1
        E = F - shell
        if E:
            residual += 1
            r = max_degree(E, bits)
            assert r <= d-n
            assert prod(counts[x] for x in E) >= m**(len(E)-r)

print("Full-union families through four points", families)
print("Principal filters", intervals)
print("Nonempty residual samples", residual)
