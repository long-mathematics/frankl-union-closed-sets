"""Condition on three disjoint triples, and the presence of one four-set."""
from itertools import product
from collections import Counter,defaultdict
from math import comb,prod
from limits import plus,cap
from flagged import hulls
D=(3,3,3,6)
def sub(a):return product(*(range(x+1) for x in a))
def vol(a,b):return prod(comb(x,y)for x,y in zip(a,b))
def canon(a):return (*sorted(a[:3]),a[3])
def X(b):return {(380,3,*canon(b)):1}
H=X((0,0,0,0))
def joint(a,h,j):
    b=tuple(x+y for x,y in zip(h,j))
    if sum(b) in (0,15) or h==a and not sum(j):return X(a)
    if b[3]==0 and all(z in (0,3)for z in b):return X(a)
    if sum(b)<=3:return {}
    def key(p,q):
        return (382,*canon(tuple(zip(p,q,h))))
    k=key(a,b)
    if sum(b)==4:k=min(k,key(b,a))
    return {k:1}
def common(lo,hi,P,R,rows):
    mass=plus(*[(1,c)for c in rows.values()])
    yield plus((lo,P),(-1,mass))
    yield plus((-hi,P),(1,mass))
    yield plus((12,P),(-1,rows[14]))
    yield plus((1,rows[4]),(-68,P))
    yield plus((165,P),(-10,rows[14]),*[(2*i-15,z)for i,z in rows.items()])
    for d,z in R:
        if d:yield plus((d,P),(1,z))
def raw(lo,hi):
    pairs=defaultdict(Counter)
    over=defaultdict(Counter)
    for a,na in Counter(canon(a) for a in sub(D) if sum(a)==4).items():
        r=tuple(d-z for d,z in zip(D,a))
        M=na*vol(D,a)
        t=int(3 in a[:3])
        P=X(a)
        Q=plus((1,H),(-1,P))
        N=[defaultdict(Counter)for _ in range(2)]
        R=[[Counter() for _ in range(8)]for _ in range(2)]
        for j in sub(r):
            L=[Counter()for _ in range(5)]
            for h in sub(a):
                b=tuple(x+y for x,y in zip(h,j))
                s=sum(b)
                Y=joint(a,h,j)
                Z=plus((1,X(b)),(-1,Y))
                w=vol(a,h)*vol(r,j)
                for idx,A in enumerate((Y,Z)):
                    N[idx][s].update(plus((w,A)))
                    for i,(u,d) in enumerate(zip(h+j,a+r)):
                        if d:R[idx][i].update(plus((w*(2*u-d),A)))
                L[sum(h)].update(plus((vol(a,h),Y)))
                if 3<=s<15 and not(s==4 and sum(h)==4):
                    pairs[t,s,sum(h)].update(plus((M*w,Y)))
                if s>=4:
                    over[canon(b),0].update(plus((M*w,Y)))
                    if sum(h)==4:over[canon(b),1].update(plus((M*w,Y)))
                if s<4 or s==15:continue
                yield plus((1,Y),(-1,P))
                yield plus((1,Y),(-1,X(b)))
                yield plus((1,Z),(-1,Q))
                if h!=a:yield plus((1,Y),(-1,joint(a,a,j)))
                for i in range(3):
                    if b[i]==3:continue
                    u=list(h);v=list(j)
                    u[i]=a[i];v[i]=r[i]
                    y=joint(a,tuple(u),tuple(v))
                    c=list(b);c[i]=3
                    yield plus((1,Y),(-1,y))
                    yield plus((1,Z),(-1,X(c)),(1,y))
            for ray in hulls()[4]:
                if max(ray)>0:yield plus(*zip(ray,L[1:]))
        for idx,F in enumerate((P,Q)):
            yield from common(lo,hi,F,zip(a+r,R[idx]),N[idx])
    for (t,s,h),z in pairs.items():
        yield plus((1,z),(-comb(15,4)*comb(4,h)*comb(11,s-h),{(321,4,s,h,t):1}))
    sizes=Counter(canon(b) for b in sub(D))
    for (b,i),z in over.items():
        q=cap(4,sum(b)) if i else 68
        yield plus((1,z),(-sizes[b]*vol(D,b)*q,X(b)))
def flag4(lo,hi):
    seen=set()
    for row in raw(lo,hi):
        if not row or max(row.values())<=0:continue
        key=tuple(sorted(row.items()))
        if key in seen:continue
        seen.add(key)
        yield row
