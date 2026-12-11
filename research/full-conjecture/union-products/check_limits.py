"""Exact integer checks for the two examples in README.md."""
from fractions import Fraction as Q
from itertools import permutations

if not __debug__:
    raise RuntimeError("Enable assertions")


def product(a,b):
    return frozenset(x | y for x in a for y in b)


def first(system):
    degrees = {i: sum(bool(x & i) for x in system) for i in bits}
    k = max(v for v in degrees.values() if v<len(system))
    return {i for i in bits if degrees[i] == k}


# Four points. Ordinary conditional entropy along a fixed order.
a = {1, 5, 6, 7, 9, 10, 11, 13, 14, 15}
b = {12, 14}
assert product(a,a)==a and product(b,b)==b
assert len(product(a,b))==3
assert [sum(bool(x & (1<<i)) for x in a) for i in range(4)] == [7,6,6,6]
# Average marginal contribution of point 2 over the six tie-breaking orders.
# The value stored is exp(10 H(projected coordinates)).
def value(mask):
    cells = {}
    for x in a:
        cells[x & mask] = cells.get(x & mask, 0)+1
    ans = Q(10**10)
    for count in cells.values():
        ans /= count**count
    return ans


# The first bit contributes fully. The second has weight 1/2 in the
# score and the edge on that bit contributes (4/10) log 2.
score = value(1)**12 * 2**48
for order in permutations([2,4,8]):
    mask = 1+sum(order[:order.index(2)])
    score *= value(mask | 2)/value(mask)
assert score > 3**120
print("Fixed frequency order, four points, strict failure")

# Ten points. Bits 8 and 9 are y and z. The extra eight points are flags.
bits = [1<<i for i in range(10)]
y,z = 256,512
g = {x for x in range(256) if x.bit_count()>=4} | {7,56}
a = set(range(256)) | {x | y | v for x in g for v in (0,z)}
b = {255,255 | y,255 | y | z}
assert product(a,a)==a and product(b,b)==b and product(a,b)==b
assert len(a)==586 and len(g)==165
assert first(a)=={y} and first(b)=={y}
assert [sum(bool(x & i) for x in a) for i in bits] == [328]*6+[326]*2+[330,165]
# 3 times the excess is h(p) - 3 p log(3/2).
assert 293**293 * 2**495 > 165**165 * 128**128 * 3**495
# Conditioning on the flags first makes the comparison strict the other way.
# The revised excess is p * (h(2/3)/2 - log(3/2)).
assert 3**3 * 2**6 < 2**2 * 3**6
print("Conditional frequency order, ten points, strict failure")
print("Condition on the flags first, ten points, strict pass")
