"""Rational certificates for the two-copy correction. Python 3.10+, no packages."""
from fractions import Fraction as Q
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")

S = 10**24


def down(x):
    return (S*x.numerator)//x.denominator


def series(x):
    """Integer lower sum in units 1/S for log x, 1 <= x <= 2."""
    assert 1 <= x <= 2
    w = down((x-1)/(x+1))
    square = w*w//S
    term, total = w, 0
    for j in range(21):
        total += term//(2*j+1)
        term = term*square//S
    return 2*total


A = series(Q(2))
eps = Q(1, 10**17)
assert 2*Q(1, 3)**43/43/(1-Q(1, 9)) + Q(5000, S) < eps/20


@lru_cache(None)
def log(x):
    """A rational enclosure derived from the atanh expansion."""
    assert Q(1, 4096) <= x <= 4096
    x = Q(x)
    j = 0
    while x < 1:
        x *= 2
        j -= 1
    while x >= 2:
        x /= 2
        j += 1
    m = Q(series(x)+j*A, S)
    return m-eps, m+eps


a, ap = log(2)


@lru_cache(None)
def h(x):
    l, r = log(x)
    v, w = log(1-x)
    return -x*r-(1-x)*w, -x*l-(1-x)*v


def upper_exp_minus(x):
    assert x > 0
    z = down(x)
    term = total = S
    for i in range(1, 21):
        term = term*z//(i*S)
        total += term
    return Q(S, total)


def tangent(l, r):
    """All v in [l,r], with s=v^8. Check the start of the monotonicity argument."""
    s, t = l**8, r**8
    p, P = s*(2*l-1), t*(2*r-1)
    assert Q(1, 2) < p <= P < 1
    low = (a-log(1-p)[1]+s*log(p/(1-p))[0])/(-log(1-r)[0])
    high = (ap-log(1-P)[0]+t*log(P/(1-P))[1])/(-log(1-l)[1])
    alpha = (a+h(P)[0])/r-high*h(l)[1]/l
    Alpha = (ap+h(p)[1])/l-low*h(r)[0]/r
    R = t*(1-(2*l-1)**2)/((2*l-1)*(1-P))
    if not R < low <= high < 2*s:
        return False
    if not high*log(1/(2*s-1))[1] < alpha <= Alpha < 2*a:
        return False
    return upper_exp_minus((2*a-Alpha)/high)+upper_exp_minus(2*a/high) < 1


def cover(l, r, ok, depth=0):
    if ok(l, r):
        return 1
    assert depth < 20, (l, r)
    m = (l+r)/2
    return cover(l, m, ok, depth+1)+cover(m, r, ok, depth+1)


def tangent_checks():
    # At s=5/8 the curvature at d is 9/16 and 1-d=1/10.
    assert Q(9, 16)*log(10)[1] < 2*a
    l, r = Q(942, 1000), Q(995, 1000)
    assert l**8 < Q(5, 8)
    print("Tangent intervals", cover(l, r, tangent))


# Outward endpoints, in millionths. The first left endpoint bounds 1-U.
bounds = (926890, 933032, 938930, 943874, 948077, 951695, 954841,
          957603, 960046, 962223, 964175, 965936)


def band(n):
    L = Q(bounds[n-8], 10**6)
    H = Q(bounds[n-7]+1, 10**6)
    Z = 1-Q(1, 18*(n+2))
    assert Q(1, 2) < L < H < Z < 1
    if n == 8:
        assert 10*h(L)[0] > -log(1-L)[0]
        q0 = Q("0.9269")
        assert 10*h(q0)[1] < -log(1-q0)[1]
        assert L**10 < Q(1, 2) < L**9
    else:
        assert 2*L**(n+1) < 1
        assert (n+2)*h(L)[1] < -log(1-L)[1]
    assert 2*H**(n+2) > 1 > 2*H**n*(2*H-1)
    assert Z**n < Q("0.995")**8
    assert (n+1)*h(H)[1]+h(L)[1] < -log(1-H)[1]
    for q in (L, H):
        assert (2*q-1)*q**(n-1)*h(q)[0]*h(Z**n)[0] > ap*Z**(n-1)*h(Z)[1]

    def chord(l, r):
        p = r**n*(2*r-1)
        if 2*p <= 1:
            return True
        return all(1+h(p)[0]/ap > l/q+(l/q)**n*h(l)[1]/h(q)[0] for q in (L, H))

    print("n", n, "endpoints", L, H, "comparison intervals", cover(H, Z, chord))


if __name__ == "__main__":
    tangent_checks()
    for n in range(8, 19):
        band(n)
