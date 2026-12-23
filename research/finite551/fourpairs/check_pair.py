"""Compare the conditioned counts against labelled masks in a test family."""
import sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
import replay
import flag4 as f
from collections import Counter
from itertools import combinations
from fractions import Fraction
from math import comb
masks=(7,56,448,32256)
def sig(A):return tuple((A&m).bit_count() for m in masks)
def order(s):return (*sorted(s[:3]),s[3])
def pair(A,B):
    return (382,*order(tuple(zip(sig(A),sig(B),sig(A&B)))))
def single(A):return (380,3,*order(sig(A)))
four=[sum(1<<i for i in I)for I in combinations(range(15),4)]
V=32767
rep={single(A):A for A in four}
assert len(rep)==10
F={0}
for A in [*masks[:3],*rep.values(),5664,21124,30081,20574,4797,22063,16670,19533,6294,15942,25971,24293]:
    F.update(B|A for B in list(F))
F.update(V^(1<<i) for i in range(15))
den=Counter(single(A) for A in range(V+1))
p=Counter()
for k,c in Counter(map(single,F)).items():p[k]=Fraction(c,den[k])
C=Counter()
for A in set(four)&F:
    t=sum((A^(1<<i))in F for i in range(15) if A>>i&1)
    for B in F:
        C[pair(A,B)]+=1
        b=B.bit_count()
        if B!=A and 3<=b<15:C[321,4,b,(A&B).bit_count(),t]+=1
for k,A in sorted(rep.items()):
    for u,v in Counter(pair(A,B)for B in range(V+1)).items():
        p[u]=Fraction(C[u],v*den[k])
for k,n in C.items():
    if k[0]==321:
        _,a,b,h,t=k
        p[k]=Fraction(n,comb(15,4)*comb(4,h)*comb(11,b-h))
def val(row):return sum(z*p[k] for k,z in row.items())
ordinary=f.common
seen=0
def check(lo,hi,P,R,rows):
    global seen
    seen+=1
    a=next(k for k in P if k!=tuple(f.H)[0])
    positive=P[a]>0
    anchors=[A for A in four if single(A)==a and (A in F)==positive]
    assert val(P)==Fraction(len(anchors),den[a])
    for s in range(16):
        assert val(rows[s])==val(P)*sum(B.bit_count()==s for B in F)
    for j,(d,z) in enumerate(R):
        # Equal-size triple blocks are averaged over their permutations.
        i=j%4
        want=0
        for A in anchors:
            indices=[3] if i==3 else [l for l in range(3) if sig(A)[l]==a[2+i]]
            for l in indices:
                m=masks[l]&(A if j<4 else V^A)
                assert m.bit_count()==d
                want+=Fraction(sum(2*(B&m).bit_count()-d for B in F),len(indices)*den[a])
        assert val(z)==want
    return list(ordinary(lo,hi,P,R,rows))[:4]
f.common=check
n=0
for row in f.raw(len(F),len(F)):
    assert val(row)<=0,row
    if any(k[0]==321 for k in row):assert val(row)==0
    n+=1
assert seen==20
print('Members',len(F),'conditional classes',seen,'other inequalities tested',n)
