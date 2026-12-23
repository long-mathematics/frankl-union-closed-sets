"""Conditional harmonic cuts on triple layers."""
from shapes import models
from psdm import kernel,gram
from itertools import product
from functools import cache
from collections import Counter
from math import comb,prod
@cache
def dist(d,a,b):
    return [(h,comb(a,h)*comb(d-a,b-h))for h in range(max(0,a+b-d),min(a,b)+1)]
@cache
def weights(a,b,h):
    return [gram(a,b,a+b-h,l)for l in range(1,1+min(a,15-a,b,15-b))]
@cache
def data():
    out=[]
    for c,(D,_) in enumerate(models()):
        def key(s):
            if c<4:return (380,c,*sorted(s[:-1]),s[-1])
            return (380,c,s[0],min(s[1:3]),max(s[1:3]),s[3])
        H=key([0]*len(D))
        orbits=Counter(key(s) for s in product(*(range(d+1)for d in D)) if 3<=sum(s)<=14)
        keys=sorted(orbits)
        ix={k:i for i,k in enumerate(keys)}
        R=[sum(k[2:])for k in keys]
        M=[[[0]*len(keys) for _ in keys]for l in range(7)]
        for i,k in enumerate(keys):
            s=k[2:]
            vol=orbits[k]*prod(comb(d,u)for d,u in zip(D,s))
            for t in product(*(range(d+1)for d in D)):
                if not 3<=sum(t)<=14:continue
                j=ix[key(t)]
                if j>i:continue
                for y in product(*(dist(d,u,v)for d,u,v in zip(D,s,t))):
                    h=sum(a for a,b in y)
                    w=vol*prod(b for a,b in y)
                    for l,q in enumerate(weights(R[i],R[j],h)):
                        M[l][i][j]+=w*q
                for A in M:A[j][i]=A[i][j]
        out.append((H,keys,R,M))
    return out
def harmonics(rays):
    for l,w,Y in rays:
        assert type(l)==int and 1<=l<=7
        assert len(w)==16 and all(type(v)==int for v in w)
        U,G=kernel(3,l)
        z=Counter()
        for a,row in zip(U,G):
            for b,r in zip(U,row):
                for k,v in r.items():z[k]-=w[a]*w[b]*v
        for (H,K,R,M),y in zip(data(),Y,strict=True):
            assert len(y)==len(K) and all(type(v)==int for v in y)
            for a,k,row,b in zip(R,K,M[l-1],y):
                v=sum(e*f for e,f in zip(row,y))
                z[k]+=2*w[a]*v
                z[H]-=b*v
        yield {k:v for k,v in z.items() if v}
