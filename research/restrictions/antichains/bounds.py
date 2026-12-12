"""Rational helpers adapted from check_five_eighths.py, Frankl project 092d517."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from itertools import combinations

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

ZERO, ONE = F(0), F(1)
U, V = F(".6931"), F(".6932")
SCALE = 10**10

def ln_series(x):
    assert 1 <= x <= 2
    u = (x-1)/(x+1)
    p = 2*sum(u**j/j for j in range(1, 22, 2))
    return p, p+2*u**23/(23*(1-u*u))

a2, b2 = ln_series(F(2))
assert U < a2 < b2 < V

@lru_cache(None)
def lg(x):
    """Lower and upper bounds on log2(x)."""
    assert x > 0
    k = 0
    while x < 1:
        x *= 2
        k -= 1
    while x >= 2:
        x /= 2
        k += 1
    l, h = ln_series(x)
    return k+F(l*SCALE//b2, SCALE), k+F(h*SCALE//a2+1, SCALE)

@lru_cache(None)
def root(x):
    return F(isqrt(x.numerator*SCALE**2//x.denominator), SCALE)

def up(x):
    return root(x)+F(1,SCALE)

def qlog(x, side):
    return ZERO if not x else x*lg(x)[side]

def entlo(x):
    return -qlog(x,1)-qlog(1-x,1)

def preorders(n):
    if n==1:
        yield (1,)
        return
    for P in preorders(n-1):
        bit=1<<(n-1)
        for A in range(bit):
            if any(P[i]&A and not (1<<i)&A for i in range(n-1)):
                continue
            for D in range(bit):
                if any(((1<<i)&D and P[i]&D!=P[i]) or ((1<<i)&A and P[i]&D!=D)
                       for i in range(n-1)):
                    continue
                yield tuple(P[i]+bit*((A>>i)&1) for i in range(n-1))+(D+bit,)
