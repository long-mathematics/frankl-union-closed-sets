"""Rational inputs, integer power comparisons, binary logarithms."""
from fractions import Fraction as Q
from math import lcm
if not __debug__:
    raise RuntimeError("Enable assertions")

def above(terms, rhs):
    # sum a log2(x) > rhs
    scale = lcm(rhs.denominator, *(a.denominator for a,x in terms))
    product = Q(1)
    for a,x in terms:
        assert x>0
        product *= x**int(scale*a)
    assert product > Q(2)**int(scale*rhs)

assert 3**12>2**19
for h in [Q(2,3),Q(9,10)]:
    above([(-h,h),(h-1,1-h)],2*(1-h)+Q(1,4))
    print('Binary split',h,'passed')
for h in [Q(9,10),Q(4,3)]:
    for s in [1-2*h/3,(Q(11,6)-h)/2]:
        t = h+s-1
        assert 0<s<Q(1,2) and t>0
        above([(h,h),(-t,t),(-s,s),(2*s,1-s)],Q(1,4)+2*t-2*s)
        print('Exterior split',h,s,t,'passed')
