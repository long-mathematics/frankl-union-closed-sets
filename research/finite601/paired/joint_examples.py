"""Check joint endpoint counts and common-direction bounds on explicit families."""
from pathlib import Path
from random import Random
from fractions import Fraction
from math import comb
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import direct
from direct import points, V, closure, improve
from joint import shared
from collections import Counter

if __name__=="__main__":
    direct.cached=list(improve(601,929))
    rng=Random(1903)
    rows=list(shared(929))
    assert len(rows)==13125
    for j in range(6):
        seeds=[7,56,448]+[sum(rng.sample(points,4+i%6)) for i in range(5+j)]
        fam=closure(seeds)
        z=direct.check(fam,j)
        # The direct test supplies the predecessor histograms from rank seven.
        for A in fam-{0,V}:
            a=A.bit_count()
            if not 3<=a<=6:
                continue
            d=sum(A|i in fam for i in points if not A&i)
            t=sum(A^i in fam for i in points if A&i)
            z[310,a,d,t]+=Fraction(1,comb(15,a))
            for B in fam-{0,V,A}:
                h=(A&B).bit_count()
                b=B.bit_count()
                z[321,a,b,h,t]+=Fraction(1,comb(15,a)*comb(a,h)*comb(15-a,b-h))
        N=Counter(x.bit_count() for x in fam)
        for a in range(3,15):
            for b in range(3,15):
                for t in range(a+1):
                    for d in range(16-a):
                        z[718,a,b,d,t]=z[310,a,d,t]*comb(15,a)*N[b]/10**6
        def tail(a,b,tag,k):
            return sum(z[718,a,b,d,t] for t in range(a+1) for d in range(16-a)
                       if (d+t if tag==20 else d if tag==10 else t)>=k)
        for row in rows:
            for key in row:
                if key and key[0]==719:
                    _,a,b,u,v,k=key
                    z[key]=min(tail(a,b,u,k),tail(b,a,v,k))
            member=next((q for q in row if q and q[0]==310),None)
            if member and len({q[2] for q in row if q and q[0]==718})==12:
                # Use the actual size on these smaller examples.
                _,a,d,t=member
                assert sum(10**6*z[718,a,b,d,t] for b in range(3,15))==(len(fam)-2)*comb(15,a)*z[member]
                continue
            assert sum(z[k]*v for k,v in row.items())<=0
        print(len(rows),"joint histogram inequalities checked")
