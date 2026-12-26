"""Evaluate the new inequalities directly on small explicit union closures."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from diags import axes
from math import comb,lcm
from collections import Counter
from fractions import Fraction
from itertools import combinations

def check(m,gens):
    p=(15,)
    F={0,32767}
    for x in gens:F.update([x|y for y in F])
    z=Counter()
    for A in F:
        a=A.bit_count()
        if not m<=a<15:continue
        r=15-a
        T=sum(1<<i for i in range(15) if not A>>i&1 and (A|1<<i) in F)
        U=32767^A^T;d=T.bit_count();u=r-d
        C=comb(15,a)
        z[301,p,a,1,d]+=Fraction(1,C)
        for B in F:
            i=(B&U).bit_count();t=(B&T).bit_count();j=(B&A).bit_count()
            if j<a:
                if B:z[320,a,d,i,t,j]+=Fraction(1,C*comb(d,t)*comb(u,i)*comb(a,j))
            elif i:
                key=(306,p,a,d) if (i,t)==(2,0) else (308,p,a,i,t,d)
                z[key]+=Fraction(1,C*comb(r,i+t))
            elif t==1:
                c=sum(1 for l in range(15) if not B>>l&1 and (B|1<<l) in F)
                z[302,p,a,d,c]+=Fraction(1,C*r)
    n=0
    for row in axes(m):
        assert sum(v*z[k] for k,v in row.items())<=0,(row,F)
        n+=1
    return len(F),n
if __name__=='__main__':
    for m in (3,4):
        a=(1<<m)-1
        examples=[[a|(b<<m)for b in (0,1,2,12,20,24,33,65,128)], [a,240,3840,30720,15|256,240|1024,15|32|64]]
        print('Extension checks, minimum rank',m, [check(m,X) for X in examples])
