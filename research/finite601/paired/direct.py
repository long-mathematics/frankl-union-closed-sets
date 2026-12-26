"""Compare the forced-omission and paired-edge formulas against explicit families."""
import sys
from pathlib import Path
from math import comb
from collections import Counter
from fractions import Fraction
from random import Random
from itertools import combinations
if not __debug__:
    raise RuntimeError("Enable assertions")
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder))
import inherited
from test_inside import closure,get_values,points,V
from paired import loss,improve,counts
from limits import sizes,intersects,point

def check(fam,idx):
    z=get_values(fam)
    def val(row):
        return sum(v*z[key] for key,v in row.items())
    us=Counter((a|b).bit_count() for a in fam for b in fam)
    for j in sizes(15):
        s=0
        for a in sizes(15):
            for b in sizes(15):
                h=a+b-j
                if h in intersects(a,b,15):
                    s+=comb(15,a)*comb(a,h)*comb(15-a,b-h)*val(point(a,b,h,15))
        assert s==us[j]
    def forced(t):
        result=0
        for L in combinations(points,t):
            mask=sum(L)
            fibres={}
            for a in fam:
                key=a&~mask
                fibres[key]=fibres.get(key,0)|a
            result+=sum((mask&~fibres[a&~mask]).bit_count() for a in fam)
        return Fraction(result,t*comb(15,t))
    for t in range(1,10):
        assert val(loss(t))==forced(t),t
    edges={i:[a for a in fam if not a&i and (a|i) in fam] for i in points}
    target=sum(len(E)*sum(not a&i and (a|i) not in fam for a in fam) for i,E in edges.items())
    def mark(x):
        return sum(b for b in points if not x&b and (x|b) in fam)
    down=Counter()
    up=Counter()
    paired=Counter()
    for i,E in edges.items():
        for A in E:
            for Y in fam:
                B=Y&~i
                key=(A.bit_count(),B.bit_count(),(A&B).bit_count())
                (up if i&Y else down)[key]+=1
            for B in E:
                key=(A.bit_count(),B.bit_count(),(A&B).bit_count())
                paired[key]+=1
    for a in sizes(14):
        for b in sizes(14):
            for h in intersects(a,b,14):
                key=(a,b,h)
                assert val(counts(a,b,h,False))==down[key]
                assert val(counts(a,b,h,True))==up[key]
                mul=comb(15,a)*comb(a,h)*comb(15-a,b-h)*(15-a-b+h)
                z[712,min(a,b),max(a,b),h]=Fraction(paired[key],min(mul,15*929**2))
    def cell(a):return (a.bit_count(),mark(a).bit_count())
    output=Counter(cell(A|B) for A in fam for B in fam)
    for (j,d),cnt in Counter(map(cell,fam)).items():
        z[713,j,d]=Fraction(output[j,d],10**6)
        z[714,j,d]=Fraction(len(fam)*cnt,10**6)
    his=Counter()
    for A in fam-{0,V}:
        D=mark(A)
        for B in fam:
            his[A.bit_count(),D.bit_count(),(B&~(A|D)).bit_count(),(B&D).bit_count(),(B&A).bit_count()]+=1
    def triple(A):return cell(A)+(sum(A^i in fam for i in points if A&i),)
    for A in fam-{0,V}:
        j,d,t=triple(A)
        if j<7:continue
        z[715,j,d,t]+=Fraction(len(fam),10**6)
        for B in fam:
            z[716,*triple(A|B)]+=Fraction(1,10**6)
            b=B.bit_count()
            if B in (0,V,A) or A|B==A:continue
            h=(A&B).bit_count()
            z[321,j,b,h,t]+=Fraction(1,comb(15,j)*comb(j,h)*comb(15-j,b-h))
    for A in fam:
        if A.bit_count()>=7:continue
        for B in fam:
            if (A|B).bit_count()>=7:
                z[716,*triple(A|B)]+=Fraction(1,10**6)
    weighted=0
    # The final entropy inequalities assume strict failure and the size interval.
    for row in cached[:-14]:
        aux=next((k for k in row if k and k[0] in (710,717)),None)
        if aux:
            assert row[aux]<0
            z[aux]+=max(0,val(row)/-row[aux])
            assert 0<=z[aux]<=1
        elif all(not k or k[0]!=712 for k in row):
            key=next((k for k in row if k and k[0]==711),None)
            if key and row[key]<0:
                _,a,d,i,t,h=key
                n=max(0,(d-t)*his[a,d,i,t,h]-(t+1)*his[a,d,i,t+1,h])
                assert (n>0)==(val(row)>0)
                weighted+=n
                z[key]=max(Fraction(0),val(row)/-row[key])
                assert 0<=z[key]<=1
        if len(row)==2 and {k[0] for k in row if k}=={310,715}:
            # On a smaller example substitute its true size for both endpoints.
            k=next(k for k in row if k[0]==715)
            assert 10**6*z[k]==len(fam)*comb(15,k[1])*z[(310,*k[1:])]
            continue
        assert val(row)<=0,(idx,row,val(row))
    assert weighted<=target
    print(idx,len(fam),weighted,target)
    return z

if __name__=='__main__':
    rng=Random(1903)
    cached=list(improve(601,929))
    for j in range(6):
        seeds=[7,56,448]+[sum(rng.sample(points,4+i%6)) for i in range(5+j)]
        check(closure(seeds),j)
