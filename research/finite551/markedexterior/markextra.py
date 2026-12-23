"""Run the marked extension comparison at every number of unused-point additions."""
from pathlib import Path
import sys
from collections import Counter
from fractions import Fraction
from math import comb
from itertools import combinations
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
import markmom as m
if not __debug__:raise RuntimeError("enable assertions")
masks=(7,56,448,32256)
V=32767
T=masks[:3]
outside=masks[3]
def sig(A):return tuple((A&t).bit_count()for t in masks)
def sort(z):return (*sorted(z[:3]),z[3])
def single(A):return (380,3,*sort(sig(A)))
def pair(A,B):
    def key(X,Y):return (382,*sort(tuple(zip(sig(X),sig(Y),sig(X&Y)))))
    return min(key(A,B),key(B,A))if B.bit_count()==4 else key(A,B)
def adds(t):
    return sum((1<<i) for i in range(15) if not(t>>i&1)and (t|1<<i)in F)
four=[sum(1<<i for i in s)for s in combinations(range(15),4)]
simple=Counter(single(A)for A in range(V+1))
pairs=Counter()
for a in (7|8,7|512):
    n=sum(single(A)==single(a) for A in four)
    for B in range(V+1):pairs[pair(a,B)]+=n
# For pairs of two four-sets the denominator above can include both orientations.
# Count only events with an extension in the first slot, with the same convention.
old=m.common
for profile in [(0,0,1),(2,3,4),(4,5,6)]:
    F={0}
    for A in [*T,15,56|64,448|1]+[t|1<<(9+i) for t,r in zip(T,profile)for i in range(r)]:
        F.update(B|A for B in list(F))
    F.update(V^(1<<i) for i in range(15))
    F.add(V)
    p=Counter()
    for k,v in Counter(map(single,F)).items():p[k]=Fraction(v,simple[k])
    eligible=[A for A in set(four)&F if any(A&t==t for t in T)]
    for k,v in Counter(pair(A,B)for A in eligible for B in F).items():p[k]=Fraction(v,pairs[k])
    def val(row):return sum(p[k]*v for k,v in row.items())
    ref=Counter()
    num=Counter()
    den=Counter()
    for t in T:
        W=adds(t)
        U=outside&W
        d=W.bit_count()
        ref[301,(15,),3,1,d]+=1
        b,c=[x for x in T if x!=t]
        for B in range(V+1):
            a,e,z,r,s=[(B&q).bit_count()for q in (t,b,c,U,outside^U)]
            k=(384,U.bit_count(),a,min(e,z),max(e,z),r,s)
            den[k]+=1
            if B not in F:continue
            num[k]+=1
            h=(B&W).bit_count()
            i=B.bit_count()-a-h
            if B and a<3:ref[320,3,d,i,h,a]+=1
            elif a==3 and i:ref[(306,(15,),3,d) if (i,h)==(2,0) else (308,(15,),3,i,h,d)]+=1
    for k,v in num.items():
        p[k]=Fraction(v*sum(1 for t in T if (outside&adds(t)).bit_count()==k[1]),3*den[k])
    for k,v in ref.items():
        if k[0]==301:n=1
        if k[0]==320:
            _,_,d,i,h,a=k
            n=comb(d,h)*comb(12-d,i)*comb(3,a)
        if k[0]==306:n=comb(12,2)
        if k[0]==308:n=comb(12,k[3]+k[4])
        p[k]=Fraction(v,455*n)
    assert all(val(z)==0 for z in m.markmom())
    def ordinary(lo,hi,P,R,N):
        d=next(iter(P))[1]
        q=val(P)
        for a,row in N.items():assert val(row)==q*sum(B.bit_count()==a for B in F)
        # Compare each block degree sum to a direct count. The examples
        # only test identities, so omit the strict frequency and deficit cuts.
        R=list(R)
        totals=[0]*5
        for t in T:
            U=outside&adds(t)
            if U.bit_count()!=d:continue
            b,c=[x for x in T if x!=t]
            for B in F:
                for i,mask in enumerate((t,b,c,U,outside^U)):
                    totals[i]+=2*(B&mask).bit_count()-mask.bit_count()
        totals[1]=totals[2]=Fraction(totals[1]+totals[2],2)
        for (_,row),n in zip(R,totals,strict=True):assert val(row)==Fraction(n,3)
        return list(old(lo,hi,P,R,N))[:4]
    m.common=ordinary
    for z in m.split(len(F),len(F)):assert val(z)<=0,(val(z),z)
    import json
    for z in m.marked_sections(json.loads((replay.sections/"valid6.json").read_text())):assert val(z)<=0
    print('Marked counts matched',sorted((outside&adds(t)).bit_count()for t in T))
