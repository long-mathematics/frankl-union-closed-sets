"""Compare Gram forms to direct sums of squares on a union-closed example."""
from collections import Counter
from fractions import Fraction
from math import comb
from pathlib import Path
import sys
folder=Path(__file__).resolve().parent
sys.path[:0]=[str(folder.parent/"middle"),str(folder.parent/"predecessors")]
from test_counts import family
from limits import sizes,intersects,var,cap
from enrich import joincuts

def run(F):
    p=Counter({():1})
    counts=Counter()
    flags={}
    bits=[1<<i for i in range(15)]
    for A in F:
        a=A.bit_count()
        if not 3<=a<=14:continue
        T=sum(j for j in bits if not j&A and A|j in F)
        d=T.bit_count()
        l=sum(1 for j in bits if j&A and A^j in F)
        flags[A]=(d,l)
        counts[(a,)]+=1
        counts[(301,(15,),a,1,d)]+=1
        if a>3:counts[(310,a,d,l)]+=1
        for B in F:
            b=B.bit_count()
            h=(A&B).bit_count()
            if b>=a and b<15 and A!=B:counts[var(a,b,h,15)]+=1
            if a>3 and b not in (0,15) and A!=B:counts[(321,a,b,h,l)]+=1
            i=(B&~(A|T)).bit_count()
            t=(B&T).bit_count()
            if h<a and b>0:counts[(320,a,d,i,t,h)]+=1
            if h==a and i:
                if i==2 and t==0:counts[(306,(15,),a,d)]+=1
                else:counts[(308,(15,),a,i,t,d)]+=1
    for k,num in counts.items():
        if len(k)==1:den=comb(15,k[0])
        elif k[0] in (301,310):den=comb(15,k[2] if k[0]==301 else k[1])
        elif k[0] in (306,308):
            a=k[2]
            den=comb(15,a)*comb(15-a,2 if k[0]==306 else k[3]+k[4])
        elif k[0]==320:
            _,a,d,i,t,h=k
            den=comb(15,a)*comb(15-a-d,i)*comb(d,t)*comb(a,h)
        else:
            a,b,h=k[:3] if k[0]!=321 else k[1:4]
            den=comb(15,a)*comb(a,h)*comb(15-a,b-h)
        p[k]=Fraction(num,den)
    rows=[(B,B.bit_count())for B in F if B!=32767]
    for a in range(3,15):
        U=[(b,h)for b in sizes(15) if b<15 for h in intersects(a,b,15)]
        length=len(U)+16-a+(cap(a-1,a)+1 if a>3 else 0)
        w=[(j*j+5*j+3*a)%41-20 for j in range(length)]
        price=dict(zip(U,w))
        total=0
        for A in range(32768):
            if A.bit_count()!=a:continue
            v=sum(price[b,(A&B).bit_count()] for B,b in rows)
            if A in F:
                d,l=flags[A]
                v+=w[len(U)+d]
                if a>3:v+=w[len(U)+16-a+l]
            total+=v*v
        r,=joincuts(3,[(a,'up' if a==3 else 'joint',w)])
        assert sum(p[k]*v for k,v in r.items())==-total
        print('Rank',a,'coordinates',length,'sum of squares',total)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    run(family(3))
