"""A rational proof of the two-variable scalar comparison in README.md."""
from fractions import Fraction as Q
from functools import cache
from math import expm1, factorial, isqrt

S = 10**22
CL = Q(isqrt(5*S*S)-S, 2*S)
CH = CL + Q(1, 2*S)
BL, BH = 2-CH, 2-CL
LEFT, RIGHT = Q(617, 1000), Q(619, 1000)
BOT, TOP = Q(479, 1000), Q(483, 1000)


def require(test):
    if not test:
        raise ArithmeticError("certificate failed")


def down(t):
    return Q((t*S).__floor__(), S)


def up(t):
    return Q((t*S).__ceil__(), S)


def exp_bounds(t):
    """Bounds on exp(t) by scaling, Taylor summation and squaring."""
    require(0 <= t <= 32)
    t /= 32
    a = Q(1)
    for j in range(26, 0, -1):
        a = 1 + t*a/j
    lo, hi = down(a), up(a+Q(2, factorial(27)))
    for _ in range(5):
        lo, hi = down(lo*lo), up(hi*hi)
    return lo, hi


@cache
def unit_log(t):
    """Lower bound for ln(t), 1 <= t <= 2, by 28 positive terms."""
    require(1 <= t <= 2)
    u = (t-1)/(t+1)
    x, y = u.numerator, u.denominator
    p, q, a = 2*S*x, y, 0
    for j in range(1, 56, 2):
        a += p//(q*j)
        p *= x*x
        q *= y*y
    return Q(a, S)


require(2*Q(1, 3)**57/(1-Q(1, 9)) < Q(1, S))
ERR = Q(29, S)
LOG2 = unit_log(Q(2))


@cache
def log(t):
    require(t > 0)
    n = t.numerator.bit_length()-t.denominator.bit_length()
    t /= Q(2)**n
    if t < 1:
        n -= 1
        t *= 2
    v = unit_log(t)+n*LOG2
    return v+min(0, n)*ERR, v+(1+max(0, n))*ERR


def cost_hi(r):
    return (1+r)*log(1+r)[1]-r*log(r)[0]


def bnds(s):
    lo, hi = exp_bounds(s)
    return 1/(hi-1), 1/(lo-1)


def fs(r, s):
    """Derivative in s.  The product lambda*B(lambda*s) decreases in lambda."""
    a, b = r+BL, r+BH
    lo = b*bnds(b*s)[0]-bnds(s)[1]+CL*r
    hi = a*bnds(a*s)[1]-bnds(s)[0]+CH*r
    return lo, hi


def propose(r):
    # These floats only select a tangent.  Its validity is checked exactly.
    c = 0.6180339887498949
    lam = float(r)+2-c
    a, b = 0., 6.
    for _ in range(47):
        s = (a+b)*0.5
        if lam/expm1(lam*s)-1/expm1(s)+c*float(r) < 0:
            a = s
        else:
            b = s
    return Q(round((a+b)*5e10), 10**11)


@cache
def floor_at(r):
    """Lower bound at this r for all s >= 0."""
    a, b = r+BL, r+BH
    if 2*CL*r >= b-1:
        return log(a)[0]-CH*cost_hi(r)
    s = propose(r)
    require(0 < s < 6)
    v = (1-1/exp_bounds(a*s)[0])/(1-1/exp_bounds(s)[1])
    f = log(v)[0]+CL*r*s-CH*cost_hi(r)
    lo, hi = fs(r, s)
    return down(f-6*max(abs(lo), abs(hi)))


def interval(u, v, depth=0):
    # Chord of F+cL in r and an upper bound for cL's chord error.
    e = CH*(v-u)**2/(8*u*(1+u))
    z = min(floor_at(u), floor_at(v))-e
    if z > 0:
        return 1, z
    require(depth < 20)
    t = (u+v)/2
    n, x = interval(u, t, depth+1)
    m, y = interval(t, v, depth+1)
    return n+m, min(x, y)


def hessian():
    require(LEFT < CL < CH < RIGHT)
    require(BOT < -log(CH)[1] < -log(CL)[0] < TOP)
    require(fs(RIGHT, BOT)[1] < 0 and fs(LEFT, TOP)[0] > 0)
    # F_rs is positive and increases with lambda*s.
    t = (RIGHT+BH)*TOP
    lo, hi = bnds(t)
    rs = CH+hi-t*lo*(1+lo)
    lam = LEFT+BL
    rr = CL/(RIGHT*(1+RIGHT))-1/lam**2
    ss = Q(1)
    for j in range(32):
        x = BOT+(TOP-BOT)*j/32
        y = BOT+(TOP-BOT)*(j+1)/32
        a, b = bnds(y)[0], bnds(lam*x)[1]
        ss = min(ss, a*(1+a)-lam**2*b*(1+b))
    require(0 < rs < Q(28, 100) and rr > Q(36, 100) and ss > Q(22, 100))
    require(36*22 > 28**2)
    print("critical box: F_rr > 0.36, F_ss > 0.22, 0 < F_rs < 0.28")


def main():
    require(0 < CL < CH < 1 and CL*(CL+1) < 1 < CH*(CH+1))
    u, v = Q(1, 100), Q(13, 8)
    require(BL-1 > Q(3, 8) and Q(1, 8) < (1-CH)**2)
    require(-log(Q(15, 16))[1] > cost_hi(u))
    require(CL*u > bnds(Q(6))[1])
    require((2*CL-1)*v > BH-1)
    require(CH*(v+BH)*log(1+1/v)[1] < 1)
    print("tails and derivative cutoff passed")
    for x, y in ((u, LEFT), (RIGHT, v)):
        n, f = interval(x, y)
        print(x, "to", y, "intervals", n, "floor in units of 1e-12", int(f*10**12))
    hessian()


if __name__ == "__main__":
    main()
