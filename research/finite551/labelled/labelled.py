"""Gram cuts from a labelled four-set and a specified other row."""
from flag4 import sub,canon,D,H,X,joint
from itertools import combinations,groupby
from collections import Counter,defaultdict
from functools import cache
masks=(7,56,448,32256)
def mask(a):return sum(((1<<x)-1)<<s for x,s in zip(a,[0,3,6,9],strict=True))
@cache
def sig(a):return tuple((a&b).bit_count()for b in masks)
fits=list(combinations(range(15),4))
four=[sum(1<<i for i in s)for s in fits]
def key(a,b):
    h=sig(a&b)
    return next(iter(joint(sig(a),h,tuple(i-j for i,j in zip(sig(b),h)))))
def change(a):
    blocks=sorted(masks[:3],key=lambda t:(a&t).bit_count())+[masks[-1]]
    order=[i for t in blocks for i in sorted((i for i in range(15)if t>>i&1),key=lambda i:-(a>>i&1))]
    v=[1<<order.index(i)for i in range(15)]
    assert sum(v[i]for i in range(15)if a>>i&1)==mask(canon(sig(a)))
    return v
@cache
def square():
    ref={a:{b:key(a,b)for b in four}for a in set(mask(canon(sig(t))) for t in four)}
    for_a=[]
    for a in four:
        v=change(a)
        M=ref[mask(canon(sig(a)))]
        for_a.append([M[v[r]+v[s]+v[t]+v[u]] for r,s,t,u in fits])
    return for_a
def compressed(b):
    assert len(b)==4 and b==canon(b) and 5<=sum(b)<=14 and all(type(k)is int and 0<=k<=d for k,d in zip(b,D))
    # b fixes the specified row. Group A's by the orbit of (A,b).
    by_key=defaultdict(list)
    for i,a in enumerate(four):by_key[key(a,mask(b))].append(i)
    groups=list(by_key.values())
    n=len(groups)
    M=[[Counter()for _ in range(n+2)]for _ in range(n+2)]
    for i,(k,g) in enumerate(by_key.items()):
        a=g[0]
        row=square()[a]
        for j in range(i+1):
            r=Counter(row[h]for h in groups[j])
            M[i][j]=M[j][i]={u:w*len(g)for u,w in r.items()}
        M[i][n]=M[n][i]={next(iter(X(sig(four[a])))):len(g)}
        M[i][n+1]=M[n+1][i]={k:len(g)}
    M[n][n]=H
    M[n+1][n+1]=M[n][n+1]=M[n+1][n]=X(b)
    return M
def fullforms(rays):
    for b,items in groupby(rays,key=lambda item:tuple(item[0])):
        M=compressed(b)
        for _,v in items:
            assert len(v)==len(M) and all(type(x)is int for x in v)
            out=Counter()
            for i,x in enumerate(v):
                if x:
                    for j in range(i+1):
                        if v[j]:
                            w=-x*v[j]*(1 if j==i else 2)
                            for k,z in M[i][j].items():out[k]+=w*z
            yield {k:z for k,z in out.items()if z}
