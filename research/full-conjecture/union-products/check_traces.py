"""Exact checks for traces.md. Python 3.10+, standard library."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def log_int(n):
    assert n > 0
    def series(z):
        y = (z-1)/(z+1)
        low = sum(2*y**j/j for j in range(1, 31, 2))
        return low, low+2*y**31/(31*(1-y*y))
    d = n.bit_length()-1
    a, b = series(F(n, 2**d))
    c, e = series(F(2))
    return a+d*c, b+d*e


def lower(coef, n):
    return coef*log_int(n)[int(coef < 0)]


def pair(u, a, b, c):
    # The four counts in order 00,10,01,11. Compute m^2*(D-D_ind).
    m = u+a+b+c
    x, y = a+c, b+c
    gap = x*y-c*m
    assert gap >= 0
    A, B = a*(2*u+a), b*(2*u+b)
    C = m*m-u*u-A-B
    val = sum(lower(i, j) for i, j in [(u*(m-u), u), (a*m-A, a),
                                       (b*m-B, b), (c*m-C, c)])
    for p in (x, y):
        q = m-p
        val += lower(p*q, p)+lower(-p*q, q)
    if gap:
        assert val > gap+F(gap**2, 2*x*y)
    else:
        assert u*c == a*b


def residual_sign(counts):
    m = sum(counts)
    s = [v*m for v in counts]
    for i, a in enumerate(counts):
        for j, b in enumerate(counts):
            s[i | j] -= a*b
    return prod(n**k for n, k in zip(counts, s) if k > 0) - prod(
           n**(-k) for n, k in zip(counts, s) if k < 0)


def ratios(counts):
    # Multiplicative inversion over supersets. No rounding.
    ds = range(len(counts))
    factors = {}
    for i in reversed(ds):
        factors[i] = F(counts[i])/prod(r for j, r in factors.items() if i | j == j)
    scale = prod(r.denominator for r in factors.values())
    for i in ds:
        value = prod(r.numerator if i | j == j else r.denominator
                     for j, r in factors.items())
        assert value == scale*counts[i]
    return factors, scale


def tag(t):
    # Empty row plus the t-1 greatest binary masks.
    top = (1 << (t-1).bit_length())-1
    return frozenset([0, *range(top-t+2, top+1)])


def explicit_cell(counts):
    factors, scale = ratios(counts)
    blocks, pos = [], 0
    for d, f in factors.items():
        for t, positive in [(f.numerator, True), (f.denominator, False)]:
            if t == 1:
                continue
            block = frozenset(x << pos for x in tag(t))
            blocks.append((d, positive, block))
            pos += (t-1).bit_length()
    cells = []
    for i in range(len(counts)):
        C = {0}
        for d, positive, block in blocks:
            use = ((i | d) == d) == positive
            B = block if use else {max(block) if positive else 0}
            C = {x | y for x in C for y in B}
        assert len(C) == counts[i]*scale
        cells.append(C)
    for i, A in enumerate(cells):
        for j, B in enumerate(cells):
            assert {x | y for x in A for y in B} == cells[i | j]


pairs = 0
for u, a, b, c in product(range(1, 17), repeat=4):
    if u*c < a*b:
        pair(u, a, b, c)
        pairs += 1
print("Strictly negatively correlated positive 2x2 tables, counts through 16:", pairs)

for counts in product(range(1, 5), repeat=4):
    explicit_cell(counts)
print("All products for 256 explicit two-point profiles passed")

for counts in product(range(1, 4), repeat=8):
    ratios(counts)
print("Multiplicative inversion for 6561 three-point profiles passed")

counts = [50, 59, 59, 50, 59, 50, 50, 58]
m = sum(counts)
for i in (1, 2, 4):
    p = sum(a for r, a in enumerate(counts) if i & r)
    assert 2*p == m-1
    for j in (1, 2, 4):
        if i == j:
            continue
        both = sum(a for r, a in enumerate(counts) if i & r and j & r)
        assert m*both < p*p
        assert residual_sign([m-2*p+both, p-both, p-both, both]) > 0
        assert p-both == m-2*p+both and counts[i] > counts[0]
assert residual_sign(counts) < 0
R, scale = ratios(counts)
assert R[1] == F(1711,1250)
assert sum(a for r, a in enumerate(counts) if r & 6) > m//2
print("Strict triple obstruction: marginals 217/435, joint pairs 108/435")
print("Every pair positive, triple negative. Exact scale:", scale)
print("Exterior bits:", sum((n-1).bit_length() for r in R.values()
                            for n in (r.numerator, r.denominator)))
