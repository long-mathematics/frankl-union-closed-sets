"""Test threshold counts using actual common directions on six families."""
from pathlib import Path
from random import Random
from fractions import Fraction
from math import comb
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import direct
from direct import points, V, closure, improve
from thresholds import tails_by_size
from collections import Counter

if __name__=="__main__":
    direct.cached=list(improve(601,929))
    rng=Random(1903)
    rows=list(tails_by_size(929))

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
        # Fill a tail count for each of the four possible membership patterns.
        D={A:sum(i for i in points if not A&i and A|i in fam) for A in fam}
        T={A:sum(i for i in points if A&i and A^i in fam) for A in fam}
        e=Counter()
        for A in fam-{0,V}:
            for B in fam-{0,V,A}:
                a,b,h=A.bit_count(),B.bit_count(),(A&B).bit_count()
                for u,v in ((0,0),(0,1),(1,0),(1,1)):
                    mask=(A if u else V^A)&(B if v else V^B)
                    for k in range(1,1+(mask&(T[A] if u else D[A])).bit_count()):
                        e[a,b,h,u,v,k]+=1
        for row in rows:
            for key in row:
                if key[0]==720:
                    _,a,b,h,u,v,k=key
                    z[key]=Fraction(min(e[a,b,h,u,v,k],e[b,a,h,v,u,k]),10**6)
            assert sum(z[k]*v for k,v in row.items())<=0
        print(len(rows),"intersection and threshold inequalities checked")
