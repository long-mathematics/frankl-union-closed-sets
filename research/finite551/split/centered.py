"""Subtract mean counts per rank before testing four-set features."""
from incidence import *
from shapes import models
from limits import plus
def profile(c,a):
    if c<4:return (*sorted(a[:-1]),a[-1])
    return (a[0],*sorted(a[1:3]),a[-1])
@cache
def totals():
    out={}
    for a in set(canon(w)for w in sub(D)if sum(w)==4):
        p=tuple(d-z for d,z in zip(D,a))
        row=[Counter() for _ in range(16)]
        for h in sub(a):
            for j in sub(p):
                J=joint(a,h,j)
                if J:row[sum(h)+sum(j)][next(iter(J))]+=vol(a,h)*vol(p,j)
        out[a]=row
    return out
@cache
def centered(k):
    G,blocks=pieces(k)
    n=comb(15,k)
    ranks=list(range(max(k,3),15))
    G0=[]
    for i,a in enumerate(ranks,1):
        row=[]
        for j,b in enumerate(ranks,1):
            T=Counter()
            for h in intersects(a,b,15):
                T[var(a,b,h,15)]+=comb(15,a)*comb(a,h)*comb(15-a,b-h)
            row.append(plus((n*n,G[i][j]),(-n*comb(a,k)*comb(b,k),T)))
        G0.append(row)
    out=[]
    allcounts=[Counter()for _ in range(16)]
    for b in sub(D):allcounts[sum(b)][next(iter(X(b)))]+=vol(D,b)
    C=sorted(set(canon(t)for t in sub(D)if sum(t)==k))
    for c,(N,M,L)in zip(C,blocks,strict=True):
        E=[]
        for i,entry in enumerate(L):
            if i==len(L)-1:
                mass=N
                T=allcounts
            else:
                mass=N*next(iter(M[i][-1].values()))
                a=next(iter(M[i][-1]))[2:]
                T=totals()[a]
            E.append([plus((n,entry[j]),(-mass*comb(b,k),T[b]))for j,b in enumerate(ranks,1)])
        out.append((N,M,E))
    for lab,(dims,_)in enumerate(models()):
        if lab==3:continue
        z=Counter(profile(lab,c)for c in sub(dims)if sum(c)==k)
        for c,num in sorted(z.items()):
            N=num*vol(dims,c)
            M=[[{(380,lab,*([0]*len(c))):1}]]
            E=[Counter()for _ in ranks]
            for b in sub(dims):
                a=sum(b)
                if a not in ranks:continue
                key=(380,lab,*profile(lab,b))
                m=0 if min(y-x for x,y in zip(c,b))<0 else vol(tuple(d-x for d,x in zip(dims,c)),tuple(y-x for x,y in zip(c,b)))
                E[ranks.index(a)][key]+=N*(n*m-comb(a,k)*vol(dims,b))
            out.append((N,M,[E]))
    return G0,out
def centerforms(directions):
    for k,w,ys in directions:
        assert type(k) is int and 1<=k<=3
        G,blocks=centered(k)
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
