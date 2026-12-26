"""Compare both orientations of the common edge count with the two endpoint bounds."""
from pathlib import Path
from random import Random
from fractions import Fraction
from math import comb
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import direct
from direct import points, V, closure, improve
from overlap import overlap

if __name__=="__main__":
    direct.cached=list(improve(601,929))
    rng=Random(1903)
    rows=list(overlap(929))
    assert len(rows)==4131
    for j in range(6):
        seeds=[7,56,448]+[sum(rng.sample(points,4+i%6)) for i in range(5+j)]
        fam=closure(seeds)
        z=direct.check(fam,j)
        # The direct test supplies the predecessor histograms from rank seven.
        for A in fam-{0,V}:
            a=A.bit_count()
            if not 4<=a<=6:
                continue
            d=sum(A|i in fam for i in points if not A&i)
            t=sum(A^i in fam for i in points if A&i)
            z[310,a,d,t]+=Fraction(1,comb(15,a))
            for B in fam-{0,V,A}:
                h=(A&B).bit_count()
                b=B.bit_count()
                z[321,a,b,h,t]+=Fraction(1,comb(15,a)*comb(a,h)*comb(15-a,b-h))
        for row in rows:
            assert sum(z[k]*v for k,v in row.items())<=0
        print(len(rows),"common edge inequalities checked")
