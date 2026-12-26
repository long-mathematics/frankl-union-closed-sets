"""Rational constants and small-family checks for the prefix estimate."""
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations
from math import factorial

if not __debug__:
    raise RuntimeError('Enable assertions')


def ln(x):
    # Positive series for x>=1. Invert for x<1.
    if x < 1:
        l, h = ln(1/x)
        return -h, -l
    y = (x-1)/(x+1)
    z = 2*sum(y**j / j for j in range(1, 56, 2))
    return z, z+2*y**57/(57*(1-y*y))


def ex(x):
    assert 0 < x < 2
    z = sum((-x)**j/factorial(j) for j in range(26))
    return z, z+x**26/factorial(26)


def constants():
    p, k, u, q = Q(17,40), Q('.95357'), Q('.755'), Q('.513')
    c = (1-2*p)/k
    lo, hi = ln(Q(2))
    entropy_lo = -(p*ln(p)[1]+(1-p)*ln(1-p)[1])/hi
    assert 2*p*(1-2*p) < k*(entropy_lo-2*p)
    lam0 = 3*ln(Q(3))[0]/(4*hi)-1
    lam1 = 3*ln(Q(3))[1]/(4*lo)-1
    assert 0 < lam0 < lam1 < Q('.19')
    r0, r1 = -ln(1-q)[1]/hi, -ln(1-q)[0]/lo
    e1 = -ln(4*q*(1-q))[0]/lo
    a, b = [], []
    for j in range(3):
        x, y = ex((c+j)*u)
        a.append((1-y)/(c+j))
        b.append((1-x)/(c+j))
    x, y = ex(c*u)
    n0 = (1-2*p)*a[0]-2*lam1*p*(b[0]-a[1])
    m0 = 4*a[0]-2*(1+lam1)*p*(b[0]-2*a[1]+b[2])+2*k*x
    m1 = 4*b[0]-2*(1+lam0)*p*(a[0]-2*b[1]+a[2])+2*k*y
    d0, d1 = m0/r1-b[0]-k*y, m1/r0-a[0]-k*x
    assert 0 < d0 <= d1 and 0 < m0 <= m1
    delta = (n0-m1*e1/(2*r0))/d1
    assert delta > Q('.02599662')
    rate = 2*p*(1-delta)
    assert rate < Q('.827903') and rate*Q('1.207871') < 1
    assert Q('.2597558') < a[0]/d1 <= b[0]/d0 < Q('.2597559')
    print('delta > 0.02599662, rate < 0.827903, reciprocal > 1.207871')
    print('0.2597558 < product coefficient < 0.2597559')


def families(n):
    for mask in range(1, 1 << (1 << n)):
        f = tuple(x for x in range(1 << n) if mask >> x & 1)
        if all(x | y in f for x, y in combinations(f, 2)):
            yield f


def marks(F, order):
    if not order:
        return {x: 0 for x in F}
    i = order[0]
    low = marks(tuple(x for x in F if not x & i), order[1:])
    high = marks(tuple(x for x in F if x & i), order[1:])
    for x in low:
        if any(not y & low[x] for y in high):
            low[x] |= i
    return low | high


def check_edges():
    n = 4
    count = 0
    for F in families(n):
        total = sum(x.bit_count() for x in F)
        missing = {(x, i) for x in F for i in (1, 2, 4, 8) if x & i and x ^ i not in F}
        assert len(F)**(2*len(F)) <= 2**(4*total-len(missing))
        for order in permutations((1, 2, 4, 8)):
            count += 1
            marked = marks(F, order)
            prefix = 0
            for i in order:
                unmatched = sum(1 for x in F if x & i)-sum(1 for x in F if marked[x] & i)
                forced = 0
                for x, j in missing:
                    if j != i:
                        continue
                    below = [y for y in F if y | x == x and not y & i]
                    if not any((x ^ y) & prefix == 0 for y in below):
                        forced += 1
                assert unmatched >= forced
                prefix |= i
    assert count == 4959*24
    print('four-point families and orders', count, 'positions', 4*count)


@cache
def bits(n):
    x = n**4096
    b = x.bit_length()-1
    return Q(b, 4096), Q(b+(x != 1 << b), 4096)


def mixtures():
    # Two equiprobable families, then mix with the empty-row singleton
    # to reach the cap if needed. Product sizes give J.
    pairs = losses = 0
    for F, G in combinations_with_replacement(families(3), 2):
        pairs += 1
        ps = [(Q(sum(x >> i & 1 for x in F), len(F)) +
               Q(sum(x >> i & 1 for x in G), len(G)))/2 for i in range(3)]
        t = min(1, Q(17,40)/max(ps)) if max(ps) else Q(1)
        m = len(F)*len(G)
        L = t*bits(m)[1]/2
        prod = len({x | y for x in F for y in G})
        gap = t*t*(2*bits(prod)[0]-bits(m)[1])/4+t*(1-t)*bits(m)[0]/2
        coeff = Q('.2597559') if gap < 0 else Q('.2597558')
        assert L <= 2*t*sum(ps)*(1-Q('.02599662'))+coeff*gap
        losses += gap < 0
    print('three-point labelled pairs', pairs, 'negative product gaps', losses)


if __name__ == '__main__':
    constants()
    check_edges()
    mixtures()
    print('PASS')
