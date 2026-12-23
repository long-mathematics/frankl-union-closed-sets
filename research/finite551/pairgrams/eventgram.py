"""Add the membership of one row to all orbit counts of four-sets."""
from fourgram import matrices,sub,canon,D,vol,joint,X,plus,Counter,cache
from math import comb
@cache
def event(b):
    assert len(b)==4 and b==canon(b) and all(0<=v<=d for v,d in zip(b,D))
    U,R=matrices()[0]
    n=len(U)
    M=[r[n:]+[Counter()] for r in R[n:]]
    M.append([Counter()for _ in range(len(M)+1)])
    M[-1][-1].update(X(b))
    M[-1][-2].update(X(b))
    orbits=list(Counter(canon(a) for a in sub(D)if sum(a)==4))
    d=tuple(x-y for x,y in zip(D,b))
    for h in sub(b):
        for u in sub(d):
            if sum(h)+sum(u)!=4:continue
            a=tuple(x+y for x,y in zip(h,u))
            j=tuple(x-y for x,y in zip(b,h))
            t=orbits.index(canon(a))
            M[-1][t].update(plus((vol(b,h)*vol(d,u),joint(a,h,j))))
    for i in range(len(M)-1):M[i][-1]=M[-1][i]
    return M
def additional_grams(rays):
    for b,v in rays:
        M=event(tuple(b))
        assert len(v)==len(M) and all(type(z)is int for z in v)
        yield plus(*[(-x*y,r)for x,line in zip(v,M)for y,r in zip(v,line)])
