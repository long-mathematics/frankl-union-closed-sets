"""Test counts of actual union representations on six families."""
from pathlib import Path
from random import Random
from fractions import Fraction
from math import comb
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import direct
from direct import points, V, closure, improve
from extensions import extensions
from collections import Counter

if __name__=="__main__":
    direct.cached=list(improve(601,929))
    rng=Random(1903)
    rows=list(extensions(929))

    for j in range(6):
        seeds=[7,56,448]+[sum(rng.sample(points,4+i%6)) for i in range(5+j)]
        fam=closure(seeds)
        z=direct.check(fam,j)
        marks={A:sum(A|i in fam for i in points if not A&i) for A in fam}
        for A in fam:
            for B in fam:
                a,b=A.bit_count(),B.bit_count()
                j=(A|B).bit_count()
                if 3<=j<=14 and a<=b<j:
                    z[722,j,a,b,marks[A|B]]+=Fraction(1,10**6)
        for row in rows:
            assert sum(z[k]*v for k,v in row.items())<=0,row
        print(len(rows),"extension inequalities checked")
