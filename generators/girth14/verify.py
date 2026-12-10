"""Exact check of the incidence-girth 14 frequency bound. Python 3.9+."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import gcd
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

ALPHA = F(2591, 2409)  # .5182 / .4818


def unit(v):
    g = gcd(*v)
    return tuple(x//g for x in v)


def turn(p, q, r):
    a,b,c = p
    d,e,f = q
    g,h,i = r
    return (a*e*i + b*f*g + c*d*h) - (c*e*g + b*d*i + a*f*h)


def hull(generators):
    # Normalize by a+b+c in the first two coordinates. The determinant
    # of homogeneous triples has exactly the orientation sign in this chart.
    pts = sorted({unit(v) for v in generators if any(v)},
                 key=lambda u: (F(u[0],sum(u)), F(u[1],sum(u))))
    if len(pts) <= 2:
        return tuple(pts)

    def chain(seq):
        stack = []
        for r in seq:
            while len(stack) > 1 and turn(stack[-2],stack[-1],r) <= 0:
                stack.pop()
            stack.append(r)
        return stack[:-1]

    return tuple(chain(pts) + chain(reversed(pts)))


@lru_cache(None)
def combine(cone, number):
    f = [(b+c,a+b,b) for a,b,c in cone]
    rows = [(1,1,1)]
    for _ in range(number):
        rows = hull((a*d,b*e,c*g) for (a,b,c),(d,e,g) in product(rows,f))
    return hull((x,y-z,z) for x,y,z in rows)


def polygon(k, distance):
    cone = ((1,0,0),(0,1,0),(0,0,1))
    for level in range(distance-1,0,-1):
        cone = combine(cone, k-1 if level%2 else 2)
    assert all(a+b > 0 for a,b,c in cone)
    return [(F(b+c,a+b),F(b,a+b)) for a,b,c in cone]


def check_small(k, Q, slopes):
    P = polygon(k,6)
    labels = range(len(P))
    pairs = list(combinations_with_replacement(labels,2))
    assert len(slopes) == len(pairs)
    correction = {}
    for ij,(a,b) in zip(pairs,slopes):
        h = max(a*x+b*y for x,y in Q)
        correction[ij] = [(a*x+b*y-h)/10**10 for x,y in P]
    maximum = F(0)
    for i,j,l in combinations_with_replacement(labels,3):
        cost = ALPHA*P[i][0]*P[j][0]*P[l][0] + P[i][1]*P[j][1]*P[l][1]
        rhs = correction[i,j][l]+correction[i,l][j]+correction[j,l][i]
        maximum = max(maximum, cost-rhs)
    return maximum


def check():
    table = json.loads(Path(__file__).with_name('dual.json').read_text())
    for k in range(3,12):
        Q = polygon(k,7)
        if k<=4:
            upper = check_small(k,Q,table[str(k)])
        else:
            upper = ALPHA*max(x for x,y in Q)**3 + max(y for x,y in Q)**3
        assert upper < 1
        display = (10**9 * upper.numerator + upper.denominator - 1)//upper.denominator
        print("k =",k,"upper bound in billionths",display,flush=True)
    assert 22*F(3,4)**11 < 1 and F(3,4)**11 < F(1,10)
    assert 1-F(9,20)**2 < F(4,5)
    assert F(4,5)**11 < F(1,10)
    assert (1+ALPHA)*F(10,13)**3 < 1
    print("All tests passed.")


if __name__ == '__main__':
    check()
