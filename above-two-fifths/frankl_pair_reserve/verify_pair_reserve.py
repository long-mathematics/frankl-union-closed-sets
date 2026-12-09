#!/usr/bin/env python3
"""Exact algebra checks and high-precision stress tests for pair_reserve.md.

The continuum proof is analytic. This verifier checks the rational algebra,
endpoint conventions, iid-mixing constants, and representative entropy values.
It does not establish a universal frequency record.
"""
from fractions import Fraction as F
from itertools import product
import json
import random
import mpmath as mp

mp.mp.dps = 90


def abc(p):
    a, b, d = p[2] + p[3], p[1] + p[3], p[3]
    return a, b, d, d-a*b, p[2], p[1]


def trans(p):
    return (p[0], p[2], p[1], p[3])


def n(x):
    return mp.mpf(x.numerator)/x.denominator if isinstance(x, F) else mp.mpf(x)


def h(x):
    x = n(x)
    if x == 0 or x == 1:
        return mp.mpf(0)
    return -x*mp.log(x) -(1-x)*mp.log1p(-x)


def entropy(p):
    return -sum(n(x)*mp.log(n(x)) for x in p if x)


def reserve(p, q):
    a,b,d,c,al,be = abc(p)
    ap,bp,dp,cp,alp,bep = abc(q)
    z = (1-a*ap-b*bp+d*dp, b*bp-d*dp, a*ap-d*dp, d*dp)
    base = h(a*ap)
    for s,t in product((0,1), repeat=2):
        ps = a if s else 1-a
        qt = ap if t else 1-ap
        if ps and qt:
            r = (d if s else be)/ps
            rp = (dp if t else bep)/qt
            base += n(ps*qt)*h(r*rp)
    return entropy(z)-base


def poly(p,q):
    a,b,d,c,al,be = abc(p)
    ap,bp,dp,cp,alp,bep = abc(q)
    return 8*(c*c*bep*bep+cp*cp*be*be)+32*(ap*c*bep-a*cp*be)**2


def exact_jensen(p,q):
    a,b,d,c,al,be = abc(p)
    ap,bp,dp,cp,alp,bep = abc(q)
    M = 1-a*ap
    if not M:
        assert poly(p,q) == 0
        return F(0)
    branches=[]
    for s,t in ((0,0),(1,0),(0,1)):
        ps=a if s else 1-a
        qt=ap if t else 1-ap
        if ps and qt:
            r=(d if s else be)/ps*(dp if t else bep)/qt
            branches.append((ps*qt,r))
    j=2/M*sum(wi*wj*(ri-rj)**2
              for k,(wi,ri) in enumerate(branches)
              for wj,rj in branches[k+1:])
    assert j >= poly(p,q), (p,q,j,poly(p,q))
    if 0<a<1 and 0<ap<1:
        algebra=2/M*(bep*bep*c*c/(a*(1-a))
              +be*be*cp*cp/(ap*(1-ap))
              +(ap*c*bep-a*cp*be)**2/(a*(1-a)*ap*(1-ap)))
        assert j == algebra
    return j


def tables(total):
    return [tuple(F(x,total) for x in (a,b,c,total-a-b-c))
            for a in range(total+1) for b in range(total-a+1)
            for c in range(total-a-b+1)]


def expectation(vals, weights):
    return sum(x*w for x,w in zip(vals,weights))


def psi(ps, weights):
    cs=[abc(p)[3] for p in ps]
    als=[abc(p)[4] for p in ps]
    bes=[abc(p)[5] for p in ps]
    abs_=[abc(p)[0]*abc(p)[5] for p in ps]
    bas=[abc(p)[1]*abc(p)[4] for p in ps]
    C=expectation([x*x for x in cs],weights)
    AB=expectation([x*x+y*y for x,y in zip(als,bes)],weights)
    dets=[]
    for vs in (abs_,bas):
        det=C*expectation([x*x for x in vs],weights)-expectation([x*y for x,y in zip(cs,vs)],weights)**2
        assert det >= 0
        dets.append(det)
    return 8*C*AB+32*sum(dets)


def frequency_threshold():
    """Exact rational enclosure of (6925543-3074457 sqrt(5))/10000000."""
    lo=F('0.00508481540999290693')
    hi=F('0.00508481540999290694')
    sqrt5_upper=(6925543-10000000*lo)/3074457
    sqrt5_lower=(6925543-10000000*hi)/3074457
    assert sqrt5_upper>0 and sqrt5_upper**2>5
    assert sqrt5_lower>0 and sqrt5_lower**2<5
    return {'p0':'0.3851086',
            'kappa0_exact':'(6925543-3074457*sqrt(5))/10000000',
            'kappa0_lower':str(lo),'kappa0_upper':str(hi),
            'exact_enclosure_check':'passed by rational squaring'}


def main():
    exact_count=0
    ps=tables(6)
    for p,q in product(ps,repeat=2):
        exact_jensen(p,q)
        exact_count+=1
    rng=random.Random(20261204)
    samples=[]
    for _ in range(500):
        pair=[]
        for _ in range(2):
            counts=[rng.randrange(101) for _ in range(4)]
            if not sum(counts):
                counts[0]=1
            pair.append(tuple(F(x,sum(counts)) for x in counts))
        samples.append(pair)
    # Explicit near-endpoint and singular tables.
    singular=[(F(1),F(0),F(0),F(0)),(F(0),F(1),F(0),F(0)),
              (F(0),F(0),F(1),F(0)),(F(0),F(0),F(0),F(1)),
              (F(1,2),F(0),F(0),F(1,2)),(F(0),F(1,2),F(1,2),F(0))]
    for k in (2,5,12,25):
        e=F(1,10**k)
        singular.extend([(1-3*e,e,e,e),(e,1-3*e,e,e),(e,e,1-3*e,e),
                         (e,e,e,1-3*e)])
    samples.extend(product(singular,repeat=2))
    worst=mp.inf
    for p,q in samples:
        exact_jensen(p,q)
        gap=reserve(p,q)-n(poly(p,q))
        assert gap >= -mp.mpf('1e-75'), (p,q,gap)
        worst=min(worst,gap)
    mixes=0
    for _ in range(40):
        members=[rng.choice(ps) for _ in range(4)]
        raw=[rng.randrange(1,10) for _ in members]
        weights=[F(x,sum(raw)) for x in raw]
        lhs_poly=sum(w*v*(poly(p,q)+poly(trans(p),trans(q)))/2
                     for p,w in zip(members,weights) for q,v in zip(members,weights))
        assert lhs_poly==psi(members,weights)
        lhs=sum(n(w*v)*(reserve(p,q)+reserve(trans(p),trans(q)))/2
                for p,w in zip(members,weights) for q,v in zip(members,weights))
        assert lhs >= n(lhs_poly)-mp.mpf('1e-75')
        mixes+=1
    nested=(F(31,100),F(0),F(3,40),F(123,200))
    forward=reserve(nested,nested)
    reverse=reserve(trans(nested),trans(nested))
    assert abs(forward)<mp.mpf('1e-75') and reverse>0
    sharp=[]
    q=(F(0),F(1),F(0),F(0))
    for k in (2,4,8):
        e=F(1,10**k)
        p=(F(1,4)+e,F(1,4)-e,F(1,4)-e,F(1,4)+e)
        sharp.append([k,mp.nstr(reserve(p,q)/n(8*e*e),25)])
    print(json.dumps({
      'exact_rational_pair_checks':exact_count,
      'high_precision_entropy_checks':len(samples),
      'iid_mixture_checks':mixes,
      'precision_digits':mp.mp.dps,
      'worst_numerical_slack':mp.nstr(worst,12),
      'nested_forward_reserve':mp.nstr(forward,25),
      'nested_reverse_reserve':mp.nstr(reverse,25),
      'nested_symmetric_reserve':mp.nstr((forward+reverse)/2,25),
      'nested_symmetric_polynomial_bound':str(psi([nested],[F(1)])),
      'sharp_coefficient_ratio_R_over_8epsilon2':sharp,
      'frequency_threshold':frequency_threshold(),
      'status':'passed; analytic proof supplies continuum validity'
    },indent=2))


if __name__=='__main__':
    main()
