import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
if not __debug__:raise RuntimeError("enable assertions")
from check_pair import p as original,F as labelled,single,pair,den,four
from remainder import *
from fractions import Fraction
from math import comb
def val(r):return sum(p[k]*v for k,v in r.items())
for typ in range(6):
    F={0}
    for A in [[],[7],[7,56],[7,56,448],[7,25],[7,11]][typ]+[15,5664,21124,30081,20574,4797,22063,16670,19533,6294,15942,25971,24293]:
        F.update([x|A for x in F])
    F.update(32767^(1<<i) for i in range(15))
    if typ==3:F=labelled
    p=Counter()
    if typ==3:p.update({k:x for k,x in original.items() if k[0]in (380,382)})
    for A in set(four)&F:
        t=sum((A^(1<<i))in F for i in range(15) if A>>i&1)
        n=sum((A|(1<<i))in F for i in range(15) if not A>>i&1)
        p[310,4,n,t]+=Fraction(1,1365)
        for B in F:
            b=B.bit_count()
            h=(A&B).bit_count()
            if 3<=b<15 and A!=B:p[321,4,b,h,t]+=Fraction(1,1365*comb(4,h)*comb(11,b-h))
    import remainder as rem
    if typ==0:
        from check_pair import ordinary as old
        def ordinary(lo,hi,P,R,rows):
            z=list(old(lo,hi,P,R,rows))
            for r in z[:2]:assert val(r)==0
            if typ==3:assert all(val(r)==0 for r in z)
            return z[:4]
        rem.common=ordinary
    for row in remainder(len(F),len(F)):
        if typ==3:assert val(row)==0
        assert val(row)<=0,(typ,val(row))
    print('Passed',typ,len(F))
