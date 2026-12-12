"""Exact arithmetic for height_triple.md. Run with Python 3.10+.

Adapted from long-mathematics/frankl-union-closed-sets,
research/feedback/check_triple_lines.py. No external dependencies.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, ceil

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
                    assert Q-(1-6*z) == 7-10*z
            else:
                assert P >= 0 and (Q >= 0 or w == 7 and z > F(13, 14))
                if w == 7:
                    assert P == 42*(1-z) >= 22-30*z
                    assert Q == 13-14*z >= 7-10*z
    assert count == 90
    print("Trace families", count)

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
    assert pairs == 423
    print("Nested pairs of pure trace families", pairs)


R = 43


def small(U):
    """Check the short range using integer numerators with denominator 1008."""
    count = 0
    for r in range(19, R):
        lost = ((r-1)//14)*(1+comb(r, 2))
        for N in range(U, sum(comb(r, k) for k in range(4))+1):
            no_exception = 168*(N-18)*r
            singletons = 56*(2*N-40)*r + (22*r-30)*r*52
            projection = 21*(2*N-62+22*(N-lost))*r
            I0 = max(1008*r*U, min(no_exception, max(singletons, projection)))
            J0 = I0 - r*1008
            M = N - r - 1
            assert J0 > 2*M*1008
            h = J0 // (M*1008)  # the secant through h and h+1 bounds the quadratic at integers
            assert (h-1)*(2*J0-(h+2)*M*1008) > 2*comb(r,3)*1008, (r,N)
            count += 1
    print("Small (r,N) cases", count)


def rule(x, y, c, d, U, fixed):
    eps = F(1, U)
    # x <= r/u <= y and c <= N/u <= d.
    delta = eps if fixed else F(0)
    r = max(F(R), F(ceil(U*x)))
    if fixed and (r > U*y or ceil(c*U) > U*d):
        return 'integer'
    k = max(0, min(13, (d-x+77*eps)//(1-eps))) if y >= 1 else 0
    full = F(13,14)*x
    if y >= 1:
        full = max(0, full-k*eps)
    B = max(1, min((c-18*eps)/6,
                   (2*c-40*eps+(22-F(30, r))*full)/18))
    for _ in range(4):
        # The quadratic estimate. Use no float divisions.
        t = d-x+max(0,k-1)*eps - int(k == 0)*delta
        if t <= 0:
            return "row count"
        short = B-eps-3*t/(2*r)
        if short > 0 and short**2 > t*y/3+(t/(2*r))**2:
            return "quadratic"
        # If the cubic estimate is to hold, a long line is necessary.
        a = (B-eps)/t
        if a <= F(1, r):
            return None
        z = a-eps/((B-eps)*(a-F(1, r)))
        if z <= 0:
            return None
        for _ in range(4):
            if z > F(1, r):
                z = max(z, (B-eps-eps/(3*(z-F(1,r))**2))/t)
        if z > F(1,2):
            return "half"
        L = F(ceil(z*r))
        if fixed:
            z = max(z, L/(U*y))
            if z > F(1, 2):
                return "half"
        D = min(y*(1-z)+eps, y-(L-1)*delta)
        if L > 2 and D < 1 and (L-1)*(1-D)+D-14*eps > d-1:
            return "line length"
        if L <= 9:
            return None
        extra = max(0, 13*z*x/14)
        if D >= 1:
            extra = max(0, extra-k*eps)
        # Unless Q forces a line exception we subdivide.
        if (1-6/L)*c <= (6-8/L)*D+(-9+6*(k+1)/L)*delta:
            return None
        if (2-18/L)*c + (22-30/L)*extra > (18-24/L)*D+(-32+18*(k+1)/L)*delta:
            return "line costs"
        # A line exception also improves the global no-exception branch.
        B1 = max(1, min((c-18*eps+(7-F(10,r))*extra)/6,
                       (2*c-40*eps+(22-F(30, r))*full)/18))
        if B1 <= B:
            return None
        assert isinstance(B1, F)
        B = F(B1*1000000//1, 1000000)  # round down
    return None


def cover(U, fixed):
    E = F(23*U-30, 22*U) if fixed else F(23, 22)
    print("Pass with U =", U, "and E =", E)
    eps = F(1, U)
    assert 1+comb(18, 2) < U
    assert 14*U-comb(14, 2) > 13*U
    assert F(1, 2)*(F(1, 2)-F(1, 19)) > F(1, 5)
    assert 26*(1-E/2-eps) > 12
    assert all((2-F(18, h))*(U+(h-1)*(U-h)) > 26*h
               for h in range(10, 52))
    small(U)
    counts = Counter()
    deepest = 0
    todo = [(F(0), E, F(1), F(13), 0)]
    while todo:
        x, y, c, d, depth = todo.pop()
        deepest = max(deepest, depth)
        why = rule(x, y, c, d, U, fixed)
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
    print("Closed rectangles", sorted(counts.items()), "maximum depth", deepest)
    print("Bounds on u, m, n", U-1, 72*(U-1)-71, (23*(U-1)-30)//22+3)


if __name__ == "__main__":
    trace_costs()
    cover(170, False)  # excludes u >= 170
    for U in range(169, 154, -1):
        cover(U, True)  # excludes u = U
