"""Rational checks for the quadratic information bound. Run with -IB."""
from fractions import Fraction as Q
from functools import cache
from math import expm1
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import bnds, cost_hi, down, exp_bounds, log, require

K = Q(846, 1000)
C = Q(15)
CUT = Q(1, 99)
TOP = Q(5, 2)
LARGE = Q(16)
PIECES = (
    (Q(0), Q(215, 1000), Q(44, 100)),
    (Q(215, 1000), Q(36, 100), Q(33, 100)),
    (Q(36, 100), Q(65, 100), Q(21, 100)),
    (Q(65, 100), TOP, Q(18, 100)),
)
LN2 = log(Q(2))[1]


def quotient(lam, s):
    if s == 0:
        return log(lam)[0]
    x = (1-1/exp_bounds(lam*s)[0])/(1-1/exp_bounds(s)[1])
    return log(x)[0]


def slopes(lam, s):
    u, v = bnds(s)
    w, z = bnds(lam*s)
    return lam*w-v, lam*z-u


@cache
def floor_at(r, index):
    a, b, d = PIECES[index]
    lam = 2+r
    if a == 0 and 2*(1-d)*r >= lam-1+d:
        return log(lam)[0]+log(1+d)[0]-K*cost_hi(r)
    # Locate a candidate supporting line. No acceptance test uses floats.
    lo, hi = float(a), float(b)
    f, g = float(lam), float(1+d)
    for _ in range(46):
        t = (lo+hi)/2
        if f/expm1(f*t)+g/expm1(g*t)-2/expm1(t)+float((1-d)*r) < 0:
            lo = t
        else:
            hi = t
    s = Q(round((lo+hi)*5e10), 10**11)
    require(a <= s <= b and 0 < s and lam*s <= 32)
    val = quotient(lam, s)+quotient(1+d, s)+(1-d)*r*s-K*cost_hi(r)
    u, v = slopes(lam, s)
    w, z = slopes(1+d, s)
    loss = min((a-s)*(v+z+(1-d)*r), (b-s)*(u+w+(1-d)*r))
    return down(val+loss)


def split(u, v, index, depth=0):
    err = K*(v-u)**2/(8*u*(1+u))
    val = min(floor_at(u, index), floor_at(v, index))-err
    if val > 0:
        return 1, val
    require(depth < 25)
    m = (u+v)/2
    n, a = split(u, m, index, depth+1)
    k, b = split(m, v, index, depth+1)
    return n+k, min(a, b)


def long_tail():
    require(exp_bounds(TOP)[0] > 10)
    left = K*exp_bounds((LN2-(1-K)*TOP)/K)[1]
    right = Q(7, 5)*(1-1/exp_bounds((TOP-LN2)/K)[0])
    require(left < right)
    # Two high forecasts. The first interval only uses h(p) <= ln 2.
    z = Q(1, 2000)
    require((1-K)*(1-log(z)[1]) > (1+K)*LN2+K*z/2)
    n = 0
    while z < 2*CUT:
        v = min(Q(101,100)*z, 2*CUT)
        L = 1-log(v)[1]
        excess = (1-K)*L-LN2-K*v/2 - K*K*LN2**2/(C*z*L*L)
        require(excess > 0)
        n += 1
        z = v
    print("Long tail passed including", n, "quadratic intervals")


def main():
    m = (1+CUT)*log(1+CUT)[0]-CUT*log(CUT)[1]
    require(C*m > K)
    require(2*Q(1,4999) < Q(1,2000))
    require(K*log(1+1/CUT)[0] > TOP)
    require(PIECES[0][0] == 0 and PIECES[-1][1] == TOP)
    require(K*(LARGE+2)/LARGE < 1)
    for j, (a, b, d) in enumerate(PIECES):
        require(0 <= a < b and 0 < d < 1)
        require(j == 0 or a == PIECES[j-1][1])
        require(2*d <= 1)
        # Both forecasts high. Minimize at r=CUT, then at s=b.
        require(slopes(1+d, b)[1]+(1-d)*CUT < 0)
        require(quotient(1+d, b)+(1-d)*CUT*b > K*cost_hi(CUT))
        # One high forecast and one low forecast.
        n, val = split(CUT, LARGE, j)
        print(f"[{a},{b}] d={d}, {n} intervals, gap >= "
              f"{int(val*10**9)}/10^9")
    long_tail()
    print("Quadratic information bound passed")


if __name__ == "__main__":
    main()
