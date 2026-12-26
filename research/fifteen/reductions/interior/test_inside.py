import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Evaluate the new inequalities on explicit families without an optimizer."""
from inside import tagged,cond,interior
from unioncuts import direct,unioncuts
from hostcuts import hostcuts,cap
from probe import local,comb
from fractions import Fraction as F
from functools import cache
from collections import Counter,defaultdict
from random import Random

V=(1<<15)-1
size=int.bit_count
points=[1<<i for i in range(15)]

def closure(seeds):
    rows={0,V}
    for A in seeds:rows.update({A|B for B in rows})
    return rows

def get_values(rows):
    @cache
    def inside(C):return [A for A in rows if A|C==C]
    @cache
    def immediate(C):return sum(x for x in points if not x&C and C|x in rows)
    @cache
    def jump(C):
        out=Counter()
        for x in points:
            if C&x:
                D=max(inside(C^x),key=size)
                assert all(B|D==D for B in inside(C^x))
                if D:out[D]+=1
        return out
    z=defaultdict(F)
    @cache
    def counts(C):
        W=inside(C)
        r=size(C)
        out=Counter()
        for A in W:
            a=size(A)
            if 3<=a<r:out[a,size(immediate(A)&C)]+=1
            for B in W:
                b=size(B)
                if a<=b:out[a,b,size(A&B)]+=1
        for a in range(3,r):assert out[0,a,0]<=cap(a,r)
        return out
    def descend(p,tops):
        r=p[-1]
        children=defaultdict(Counter)
        for C,pr in tops.items():
            for key,n in counts(C).items():
                if len(key)==2:
                    a,d=key
                    z[301,p,a,1,d]+=pr*F(n,comb(r,a))
                else:
                    a,b,h=key
                    L=local(p,a,b,h)
                    if len(p)==1:
                        if L!=() and (len(L)==3 or not a):
                            z[L]+=pr*F(n,comb(r,a)*comb(a,h)*comb(r-a,b-h))
                    elif b<r and not (a==b==h and a) and L[:2]==(200,p):z[L]+=pr*F(n,comb(r,a)*comb(a,h)*comb(r-a,b-h))
            for D,n in jump(C).items():children[size(D)][D]+=pr*F(n,r)
        for a,W in children.items():descend(p+(a,),W)
    descend((15,),{V:F(1)})
    z[()]=F(1)
    for A in rows-{0,V}:
        a=size(A)
        M=immediate(A)
        d=size(M)
        v=sum(A^x in rows for x in points if x&A)
        if a>=7:z[310,a,d,v]+=F(1,comb(15,a))
        for B in rows:
            if a>=7 and B and B!=A and A|B==A:
                z[321,a,size(B),size(B),v]+=F(1,comb(15,a)*comb(a,size(B)))
            t=size(M&B)
            i=size(B&~(M|A))
            j=size(B&A)
            if not B or (j==a and not i):continue
            if j<a: z[320,a,d,i,t,j]+=F(1,comb(15,a)*comb(d,t)*comb(15-a-d,i)*comb(a,j))
            else:
                k=(306,(15,),a,d) if (i,t)==(2,0) else (308,(15,),a,i,t,d)
                z[k]+=F(1,comb(15,a)*comb(15-a,i+t))
    return z

def test():
    if not __debug__:raise RuntimeError('enable assertions')
    L=list(tagged())+list(cond())
    blocks=list(interior())
    rng=Random(1903)
    print('Rows',len(L))
    for j in range(6):
        base=[7,56,448]+[sum(rng.sample(points,4+i%6)) for i in range(5+j)]
        fam=closure(base)
        z=get_values(fam)
        for k,row in enumerate(L):
            val=sum(z.get(v,0)*w for v,w in row.items())
            assert val<=0,(j,k,val,list(row.items())[:3])
        for r,(U,G,scales) in enumerate(blocks,7):
            mult=scales[-1]
            expected=Counter()
            for A in fam:
                if size(A)!=r:continue
                d=sum(A|x in fam for x in points if x&~A)
                v=sum(A^x in fam for x in points if x&A)
                nv=[sum(B|A==A and size(B)==a for B in fam)for a in range(3,r-1)]
                nv.extend(int(k==d)for k in range(16-r))
                nv.extend(int(t==v)for t in range(1,cap(r-1,r)+1))
                assert len(nv)==len(G)
                for l,b in enumerate(nv):
                    for j2,c in enumerate(nv):expected[l,j2]+=b*c
            for l,line in enumerate(G):
                for j2,entry in enumerate(line):
                    value=sum(z.get(k,0)*w for k,w in entry.items())
                    assert value==F(mult*expected[l,j2],comb(15,r)),(j,r,l,j2,value,expected[l,j2])
        print('Sample' ,j,'members',len(fam),'passed')
if __name__=='__main__':test()
