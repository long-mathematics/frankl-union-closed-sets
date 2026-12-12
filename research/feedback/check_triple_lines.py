"""Rational interval proof of the line bound for a triple at height seven."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")


def trace_costs():
    count = 0
    pure = []
    for mask in range(128, 256):
        t = [x for x in range(8) if mask >> x & 1]
        if any(x | y not in t for x, y in product(t, repeat=2)):
            continue
        w = len(t)
        W = sum(2*x.bit_count()-3 for x in t)
        count += 1
        if 0 in t:
            pure.append((set(t), w, W))
        for z in (0, F(1, 2), F(13, 14), 1):
            P = 7*W+3*w*(1-2*z)
            Q = 2*W+w*(1-2*z)
            if 0 in t:
                h = max(0, 2*z-1)
                assert P >= 2-18*z-8*h and Q >= 1-6*z-3*h
                if w == 8:
                    assert P-(2-18*z) == 22-30*z
            else:
                assert P >= 0 and (Q >= 0 or w == 7 and z > F(13, 14))
    print("Trace families:", count)

    pairs = 0
    for (t, w, W), (s, v, V) in product(pure, repeat=2):
        if not t <= s:
            continue
        pairs += 1
        # The upper trace family can always retain only the generic
        # baseline guarantee. Here we check the gain from the inclusion.
        for z in (0, F(1, 10)):
            P = 7*W-3*w + 7*V+3*v*(1-2*z) - (2-18*z)
            Q = 2*W-w + 2*V+v*(1-2*z) - (1-6*z)
            assert P >= -16-12*z and Q >= -5-4*z
    print("Nested pairs of pure trace families:", pairs)


U = 290
R = 43
E = F(23, 22)
eps = F(1, U)
assert 1+comb(24, 2) < U
assert 14*U-comb(14, 2) > 13*U
assert F(1, 2)*(F(1, 2)-F(1, 25)) > F(1, 5)
assert 26*(1-E/2-eps) > 12
assert 1+12*(1-26*eps) > 11
assert (2-F(18, 13))*11 > 26*26*eps
assert 21*(U-10) > 4*22*42


def small():
    count = 0
    for r in range(25, R):
        for N in range(U, sum(comb(r, k) for k in range(4))+1):
            # Lower bound on 252 times the sum of row sizes.
            a = max(252*r*U, min(42*(N-30)*r,
                    14*(2*N-80)*r+(22*r-30)*r*13))
            assert a > 2*N*252
            assert (a-N*252)*(a-2*N*252) > 2*N*comb(r, 3)*252**2
            count += 1
    print("Small (r,N) cases:", count)


def rule(x, y, c, d):
    # x <= r/u <= y and c <= N/u <= d.
    r = max(R, U*x)
    full = max(0, F(27, 14)*x-E, 3*x/4-E/14)
    if y >= 1:
        full = max(0, full-13*eps)
    B = max(1, min((c-30*eps)/6,
                   (2*c-80*eps+(22-F(30, r))*full)/18))
    # The quadratic estimate. Use no float divisions.
    short = B-3*d/(2*r)
    if short > 0 and short**2 > d*y/3+(d/(2*r))**2:
        return "quadratic"
    # If the cubic estimate is to hold, a long line is necessary.
    a = (B-eps)/(d-x+12*eps)
    if a <= F(1, r):
        return None
    z = a-eps/((B-eps)*(a-F(1, r)))
    if z <= 0:
        return None
    assert z <= 1
    L = z*r
    D = y*(1-z)+eps
    if L > 1 and D < 1 and (L-1)*(1-D) > d-1:
        return "line length"
    if L <= 9:
        return None
    extra = max(0, 13*z*x/14+x-E)
    if D >= 1:
        extra = max(0, extra-13*eps)
    # Both lower costs must be strictly positive, even after using the
    # upper bound on the number of supersets of the line.
    if ((1-6/L)*c > (6-2/L)*D+3*eps and
            (2-18/L)*c + (22-30/L)*extra > (18-6/L)*D+8*eps):
        return "line costs"
    return None


def cover():
    counts = Counter()
    deepest = 0
    todo = [(F(0), E, F(1), F(13), 0)]
    while todo:
        x, y, c, d, depth = todo.pop()
        deepest = max(deepest, depth)
        why = rule(x, y, c, d)
        if why:
            counts[why] += 1
            continue
        assert depth < 32, (x, y, c, d, depth)
        if depth % 2 == 0:
            m = (x+y)/2
            todo.extend([(x, m, c, d, depth+1), (m, y, c, d, depth+1)])
        else:
            m = (c+d)/2
            todo.extend([(x, y, c, m, depth+1), (x, y, m, d, depth+1)])
    print("Closed rectangles:", sorted(counts.items()), "maximum depth:", deepest)
    print("Bounds on u, m, n:", U-1, 72*(U-1)-71, (23*(U-1)-30)//22+3)


trace_costs()
small()
cover()
