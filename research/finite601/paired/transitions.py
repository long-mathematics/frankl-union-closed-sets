"""Average the order-dependent charge over the transition to a forced omission."""
from fractions import Fraction
from products import comparisons, forms, prod, plus, integer
from paired import loss
from gains import first
from math import isqrt

def correction(hi,k,b,F):
    c=Fraction(hi+1,2)
    # mean of delta and delta^2 across the fifteen points
    H=F['deficit']
    E=F['one']
    delta=plus((Fraction(1,30),prod(hi,H,E)))
    delta2=plus((Fraction(1,60),prod(hi,H,H)))
    val={d:d*isqrt((b*b)//d) for d in range(1,k)}
    earlier=Fraction((15-k)*(14-k),2*15*14)*602
    terms=[(10,loss(t)) for t in range(k+1,15)]
    terms+= [(earlier,prod(hi,F['center'],F['edges']))]
    # The inherited charge has subtracted hi*sum_t (L_1-L_t).
    for j in range(1,k):
        d=k-j
        terms.append((4*val[d]+(hi-2*c)*d,plus((1,loss(j)),(-1,loss(j+1)))))
    terms.extend([(-2*b*b,{():1}),(2*b*b/(c-5),plus((1,loss(k)),(-1,delta))),
                  (-2*max(val.values()),delta),(-Fraction(k-1,2),delta2)])
    return plus(*terms)

def coupled(hi,lo=601):
    assert 601<hi<=929
    F=dict(forms(lo,hi))
    add,coef,_,_,_=first(hi,lo)
    for j,row in enumerate(comparisons(lo,hi)):
        z=row[710,0]
        k=3+j//2
        for b in (25*(k-2), 32*(k-2), 40*(k-2)):
            v=plus((1,add),(coef,correction(hi,k,b,F)))
            yield integer(plus((1,row),(Fraction(z,10**7),v)))
