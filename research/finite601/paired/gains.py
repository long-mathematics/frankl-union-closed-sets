"""Refine the forced-absence penalty, the first point, and early leaves."""
from fractions import Fraction
from functools import cache
from products import comparisons, forms, integer, plus, prod, sizes
from paired import loss, loglower

@cache
def first(hi,lo):
    assert 601<hi<=929
    F=dict(forms(lo,hi))
    L={(1,a):1 for a in sizes(14)}
    U={(2,a):1 for a in range(2,15)}
    P={(0,a):1 for a in range(3,15)}
    M=plus((1,L),(1,U))
    H=F['deficit']
    E=F['one']
    def dp(f,g):return prod(hi,f,g)
    # Sums over all 15 points, so divide by 15 for a uniform point.
    add=plus((Fraction(28,25),dp(H,P)),
             (Fraction(28,375),dp(H,plus((1,U),(-1,P)))),
             (Fraction(27,2000*15),dp(M,M)),(-Fraction(3,125*15),dp(M,L)))
    centers=dp(F['center'],P)
    coef=Fraction(38196,100000)*Fraction(loglower(Fraction(2)),10**8)
    return add,coef,centers,dp(L,E),dp(L,L)

def gains(hi,lo=601):
    add,coef,centers,le,ll=first(hi,lo)
    allowed=[0,0,8,16,25,36,48,62,78,96]
    @cache
    def correction(t,c):
        return plus((hi-2*c,plus((1,loss(1)),(-1,loss(t)))),
                    (-Fraction(1,30),ll),(Fraction(c,15),le),(-Fraction(c*c,2),{():1}))
    for j,row in enumerate(comparisons(lo,hi)):
        z=row[710,0]
        k=3+j//2
        earlier=Fraction((15-k)*(14-k),2*15*14)*602
        for b in [None,300,308,316]:
            terms=[(earlier,centers)]
            if b is not None:
                terms.extend((1,correction(t,b-2*allowed[t])) for t in range(2,k+1))
            v=plus((1,add),(coef,plus(*terms)))
            yield integer(plus((1,row),(Fraction(z,10**7),v)))
