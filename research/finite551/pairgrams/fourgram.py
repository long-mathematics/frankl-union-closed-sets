"""Joint rank and four-set orbit Gram matrices."""
from flag4 import D,sub,canon,vol,joint,H,X
from limits import plus
from psdm import gram,kernel
from collections import Counter
from functools import cache
@cache
def matrices():
    # State independent features at each rank, plus ten features on three triples.
    V=Counter(canon(a) for a in sub(D)if sum(a)==4)
    orbits=list(V)
    mats=[]
    for l in range(5):
        U,G=kernel(3,l)
        if l==0:
            U=U[:-1]
            G=[r[:-1]for r in G[:-1]]
        n=len(U)+len(V)+(l==0)
        M=[[Counter()for j in range(n)]for i in range(n)]
        for i,row in enumerate(G):
            for j,r in enumerate(row):M[i][j].update(r)
        if not l:M[-1][-1].update(H)
        mats.append((U,M))
    for i,a in enumerate(orbits):
        nA=V[a]*vol(D,a)
        U,M=mats[0]
        M[i+len(U)][-1].update(plus((nA,X(a))))
        d=tuple(x-y for x,y in zip(D,a))
        for h in sub(a):
            for j in sub(d):
                b=tuple(x+y for x,y in zip(h,j))
                s=sum(b)
                v=nA*vol(a,h)*vol(d,j)
                J=joint(a,h,j)
                if not J:continue
                for l,(U,M) in enumerate(mats):
                    if s not in U:continue
                    k=len(U)+i
                    z=plus((v*gram(4,s,4+s-sum(h),l),J))
                    M[k][U.index(s)].update(z)
                    if s==4:M[k][len(U)+orbits.index(canon(b))].update(z)
    for l,(U,M) in enumerate(mats):
        if not l:
            for b in sub(D):
                if sum(b)in U:M[-1][U.index(sum(b))].update(plus((vol(D,b),X(b))))
        for i in range(len(U),len(U)+len(V)):
            for j in range(len(U)):M[j][i]=M[i][j]
            for j in range(len(U),len(U)+len(V)):assert M[i][j]==M[j][i]
            if not l:M[-1][i]=M[i][-1]
        if not l:
            for j in range(len(U)):M[j][-1]=M[-1][j]
    return mats
def forms(rays):
    for l,v in rays:
        assert type(l)is int and 0<=l<=4
        U,M=matrices()[l]
        assert len(v)==len(M) and all(type(z)is int for z in v)
        yield plus(*[(-x*y,r)for x,line in zip(v,M)for y,r in zip(v,line)])
