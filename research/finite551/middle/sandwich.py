"""Moments across a uniform middle subset, grouped by its largest member."""
from inside import *
from probe import local
from limits import point
from collections import Counter
@cache
def wait(b,r,q):
    k=q[-1]
    if k>r:return 0
    if r==b:return int(len(q)==1)
    return (r+1-k)*wait(b,r+1,q)+(q[-2]*wait(b,r+1,q[:-1]) if len(q)>1 else 0)
@cache
def trace(r,b,k,a):
    # Probability B present, J(C) has size k, and a random a-subset of J(C)
    # is present, where C is uniform of size r in B, |B|=b.
    g=Counter()
    for p in paths(k):
        if b not in p:continue
        j=p.index(b)
        coeff=weight(b,p[:j+1])*wait(b,r,p[j:])
        if coeff:g[local(p,0,a,0)]+=F(coeff,perm(15,15-b)*perm(b,b-r))
    return dict(g)
def above(r,b,e):
    return plus(*[(comb(15-r,b-r)*comb(b-r,j)*comb(15-b,e-r-j),point(b,e,r+j,15)) for j in intersects(b-r,e-r,15-r)])
def middle(r):
    # Indicators d and t, counts in a present C
    _,H,sc=list(interior())[r-7]
    G=[[{k:F(v,sc[-1]) for k,v in entry.items()}for entry in row]for row in H]
    L=[('in',a)for a in range(3,r-1)]+[('d',d)for d in range(16-r)]+[('t',t)for t in range(1,cap(r-1,r)+1)]
    norm=[comb(r,a) if key=='in' else 1 for key,a in L]
    # Zero maximum via complement
    g0=plus((1,{():1}),*[(-comb(r,k),Z(k,r-k))for k in range(3,r+1)])
    def append(V,A,nn):
        for row,tail in zip(G,A):row.extend(tail)
        G.extend([[{} for _ in L]+row for row in V])
        norm.extend(nn)
    append([[g0]],[[{}] for _ in L],[1]);L.append(('abs',0,0))
    for k in range(3,r):
        T=[0]+list(range(3,k))
        V=[[plus((comb(r,k),Q(k,r-k,a,c)))for c in T] for a in T]
        append(V,[[{}for _ in T] for _ in L],[comb(k,a)for a in T])
        L.extend(('abs',k,a) for a in T)
    def cross(key,b):
        s=15-r; j=b-r
        if key[0]=='d':
            d=key[1]
            return plus(*[(1,Yentry(3,r,d,j-t,t,r))for t in intersects(d,j,s)])
        if key[0]=='t':
            return {(321,r,b,r,key[1]):comb(s,j)}
        if key[0]=='in':
            a=key[1]
            return plus((comb(s,j)*comb(r,a),Z(b,0,a,r,a)))
        _,k,a=key
        if not k:return plus((comb(s,j),point(0,b,0,15)),*[(-comb(s,j),trace(r,b,h,0))for h in range(3,r+1)])
        return plus((comb(s,j)*comb(k,a),trace(r,b,k,a)))
    B=list(range(r+1,15))
    V=[[above(r,b,e)for e in B]for b in B]
    A=[[cross(key,b)for b in B]for key in L]
    for row,tail in zip(G,A):row.extend(tail)
    G.extend([list(x)+v for x,v in zip(zip(*A),V)])
    L.extend(('up',b)for b in B)
    norm.extend(comb(15-r,b-r) for b in B)
    return L,G,norm
