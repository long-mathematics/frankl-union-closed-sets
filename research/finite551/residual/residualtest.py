"""Direct mask checks of all five residual types, with labelled four-set anchors."""
import sys
from pathlib import Path
if not __debug__:raise RuntimeError("enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
import residual19 as r
from fractions import Fraction
from collections import Counter
from itertools import combinations
from math import comb
V=32767
four=[sum(1<<i for i in pos)for pos in combinations(range(15),4)]
old=r.common
def check(lo,hi,P,R,rows):
    assert all(val(rows[i])==val(P)*profile[i] for i in range(16))
    # The last inequalities impose deficit and degree caps on actual failures.
    return list(old(lo,hi,P,R,rows))[:4]
r.common=check
def val(row):return sum(weight*p[k]for k,weight in row.items())
for lab in [0,1,2,4,5]:
    D,B,key,X,joint=r.setup(lab)
    masks=[((1<<d)-1)<<sum(D[:i])for i,d in enumerate(D)]
    def sig(A):return tuple((A&m).bit_count()for m in masks)
    def order(v):
        if lab<3:return (*sorted(v[:-1]),v[-1])
        return (v[0],*sorted(v[1:3]),v[3])
    def single(A):return (380,lab,*order(sig(A)))
    def pair(A,B):return (390,lab,*order(tuple(zip(sig(A),sig(B),sig(A&B)))))
    rep={single(A):A for A in four}
    F={0}
    for A in [[],[7],[7,56],[],[7,25],[7,11]][lab]+list(rep.values())+[5664,21124,30081,20574,4797,22063,16670,19533,6294,15942,25971,24293]:
        F.update([x|A for x in F])
    F.update(V^(1<<i) for i in range(15))
    profile=Counter(A.bit_count()for A in F)
    den=Counter(single(A)for A in range(V+1))
    p=Counter({k:Fraction(v,den[k])for k,v in Counter(single(A)for A in F).items()})
    counts=Counter()
    for A in set(four)&F:
        t=sum((A^(1<<i))in F for i in range(15)if A>>i&1)
        for Z in F:
            counts[pair(A,Z)]+=1
            s=Z.bit_count()
            if 3<=s<15 and A!=Z:counts[321,4,s,(A&Z).bit_count(),t]+=1
    for k,A in rep.items():
        for u,n in Counter(pair(A,Z)for Z in range(V+1)).items():
            p[u]=Fraction(counts[u],n*den[k])
    for k,n in counts.items():
        if k[0]==321:
            _,a,b,h,t=k
            p[k]=Fraction(n,1365*comb(4,h)*comb(11,b-h))
    total=0
    for row in r.raw(len(F),len(F)):
        assert val(row)<=0,(lab,row,val(row))
        if any(k and k[0]==321 for k in row):assert val(row)==0
        total+=1
    print('type',lab,'rows',len(F),'orbits',len(rep),'tests',total)
