"""Gram bounds for rank counts through a common k-set, using four-set indicators."""
from labelled import four,mask,sig,square,D,sub,canon,X,H,joint
from flag4 import vol
from limits import var,intersects
from collections import defaultdict,Counter
from math import comb
from functools import cache
def cell(a,c,h):
    return canon(tuple(zip(a,c,h)))
@cache
def column(c):
    groups=defaultdict(list)
    C=mask(c)
    for i,A in enumerate(four):
        groups[cell(sig(A),c,sig(A&C))].append(i)
    n=len(groups)
    M=[[Counter()for _ in range(n+1)]for _ in range(n+1)]
    sets=list(groups.values())
    for i,g in enumerate(sets):
        rep=g[0]
        row=square()[rep]
        for j in range(i+1):
            r=Counter(row[h]for h in sets[j])
            M[i][j]=M[j][i]={u:w*len(g)for u,w in r.items()}
        M[i][n]=M[n][i]={next(iter(X(sig(four[rep])))):len(g)}
    M[n][n]=H
    return list(groups),M
@cache
def pieces(k):
    assert type(k)is int and 1<=k<=4
    ranks=[15]+list(range(max(k,3),15))
    m=len(ranks)
    G=[[Counter()for _ in ranks]for _ in ranks]
    for i,a in enumerate(ranks):
        for j,b in enumerate(ranks):
            for u in intersects(a,b,15):
                if u>=k:G[i][j][var(a,b,u,15)]+=comb(15,a)*comb(a,u)*comb(15-a,b-u)*comb(u,k)
    blocks={}
    loc={}
    for c,n in sorted(Counter(canon(t) for t in sub(D)if sum(t)==k).items()):
        keys,M=column(c)
        L=[[Counter()for _ in ranks]for _ in M]
        blocks[c]=(n*vol(D,c),M,L)
        for i,key in enumerate(keys):loc[key]=L[i]
        # The last feature is the indicator of H for this profile.
    def selections(v):
        for z in sub(tuple(min(k,d)for d in v)):
            if sum(z)==k:yield z,vol(v,z)
    @cache
    def picks(v):return tuple(selections(v))
    for b in sub(D):
        if sum(b)not in ranks:continue
        i=ranks.index(sum(b))
        for c,n in picks(b):
            blocks[canon(c)][2][-1][i].update({next(iter(X(b))):n*vol(D,b)})
    for a,N in Counter(canon(t)for t in sub(D)if sum(t)==4).items():
        p=tuple(d-z for z,d in zip(a,D))
        for h in sub(a):
            for j in sub(p):
                s=sum(h)+sum(j)
                if s not in ranks:continue
                J=joint(a,h,j)
                if not J:continue
                col=ranks.index(s)
                pair=next(iter(J))
                mult=N*vol(D,a)*vol(a,h)*vol(p,j)
                for t,n in picks(h+j):
                    c=tuple(u+v for u,v in zip(t[:4],t[4:]))
                    loc[cell(a,c,t[:4])][col][pair]+=n*mult
    return G,list(blocks.values())
def incforms(directions):
    for k,w,ys in directions:
        G,blocks=pieces(k)
        assert len(w)==len(G) and all(type(x)is int for x in w)
        z=Counter()
        def add(v,row):
            if v:
                for t,r in row.items():z[t]-=v*r
        for i,x in enumerate(w):
            for j,y in enumerate(w):add(x*y,G[i][j])
        for (N,M,L),u in zip(blocks,ys,strict=True):
            assert len(u)==len(M) and all(type(x)is int for x in u)
            for i,x in enumerate(u):
                if not x:continue
                for j,y in enumerate(u):add(x*y*N,M[i][j])
                for j,y in enumerate(w):add(2*x*y,L[i][j])
        yield {t:r for t,r in z.items()if r}
