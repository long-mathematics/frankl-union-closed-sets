"""Exact checks for signals.md using the Python standard library."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Enable assertions")


def log_bounds(n):
    # ln n, integer n >= 1, using powers of two and atanh.
    def series(v):
        z = (v-1)/(v+1)
        assert 0 <= z <= Q(1, 3)
        lo = sum(2*z**k/k for k in range(1, 36, 2))
        return lo, lo+2*z**37/(37*(1-z*z))
    r = n.bit_length()-1
    return tuple(r*u+v for u, v in zip(series(Q(2)), series(Q(n, 2**r))))


def bounds():
    a, b = log_bounds(2)
    c, d = log_bounds(3)
    h = c-Q(2, 3)*b
    assert 2*h-d > Q(".174")
    assert h-Q(2, 3)*b > Q(".174")
    # h(3/8) > 5/8 and 2 phi / 3 > 1.
    assert 3*a-(3*d+5*log_bounds(5)[1])/8 > Q(5, 8)
    assert 5 > (3-1)**2
    print("Chain costs above .174 nats per intact block and scalar comparisons checked")


def groups(rows, i):
    return {bit: [x for x in rows if (x >> i) & 1 == bit] for bit in (0, 1)}


def coupling(left, right):
    # Each row is a 4-bit word. Left bit 0 and right bit 1 are the
    # initial words. Couple positions 2 and 3 by shared uniforms.
    out = Counter()

    def walk(x, y, i, mass):
        if i == 4:
            for u, v in product(x, y):
                out[u, v] += mass/(len(x)*len(y))
            return
        xx, yy = groups(x, i), groups(y, i)
        r, s = Q(len(xx[1]), len(x)), Q(len(yy[1]), len(y))
        prob = {(1, 1): min(r, s), (0, 0): 1-max(r, s),
                (0, 1): max(0, s-r), (1, 0): max(0, r-s)}
        for (j, k), p in prob.items():
            if p:
                walk(xx[j], yy[k], i+1, mass*p)

    for x, y in product(groups(left, 0).values(), groups(right, 1).values()):
        if x and y:
            walk(x, y, 2, Q(len(x)*len(y), len(left)*len(right)))
    for bit, initial, full in [(0, left, right), (1, right, left)]:
        counts = Counter()
        for pair, mass in out.items():
            counts[(pair[bit] >> bit) & 1, pair[1-bit]] += mass
        for j, words in groups(initial, bit).items():
            for v in full:
                assert counts[j, v] == Q(len(words), len(initial)*len(full))


bounds()
cases = list(combinations(range(16), 3))
for i, left in enumerate(cases):
    for step in (0, 1, 47, 137):
        coupling(left, cases[(i+step) % len(cases)])
print("Exact coupling checks", 4*len(cases))


def finite():
    # Upper bounds for ln 2 and 2 phi / 3, and a lower bound for the latter.
    log2 = Q(".7")
    assert log_bounds(2)[1] < log2
    assert (3*Q("1.078")-1)**2 < 5 < (3*Q("1.079")-1)**2
    assert (1+72*Q("1.079")*log2)/Q(".078")+1 < 800
    gain = 2*(Q(".02")**2-Q(".01")**2)
    assert gain == Q(".0006")
    assert (1+Q(".701")*10**4)/gain <= 12*10**6
    assert 1+800+log2*12*10**6 < 9*10**6
    # ln(1/.006) in (5,6), ln(.9941/.0059) < 6.
    assert log_bounds(500)[0]-log_bounds(3)[1] > 5
    assert log_bounds(170)[1] < 6 and 9941 < 170*59
    assert Q(".006")*5 == Q(".03") and Q(".006")*(1+1+6) < Q(".06")
    assert Q(".0001")*6 == Q(".02")*Q(".03")
    cost = (Q("1.15")*9*10**6 + 4*log2*12*10**6
            + 1602 + log2*10**8 + Q(".12"))
    assert cost < 120*10**6
    assert 2*(1-Q(".425"))-1-Q(".12") == Q(".03")
    assert Q(".03")/(120*10**6) > Q(2, 10**10)
    print("At P <= .425, verified cost coefficient", cost, "and exponent 2/10^10")


finite()
