"""Reconstruct the membership and pair-probability inequalities."""
from math import comb
from collections import Counter
from functools import cache
from math import gcd
from functools import reduce

def plus(*rows):
    c=Counter()
    for w,r in rows:
        for k,v in r.items():
            c[k]+=w*v
    return {k:v for k,v in c.items() if v}

def constant(v):
    return {():v}

@cache
def cap(i,j):
    assert j>=i>=3
    if i==3:return min(j//2, 2 if j<9 else 3) if j>=4 else 1
    direct={(4,5):4,(4,6):6,(4,7):9,(4,8):11,(4,9):15,(5,7):13,(6,8):25}
    if (i,j) in direct:return direct[i,j]
    if i==j:return 1
    return j*cap(i,j-1)//(j-i)

def sizes(n,minimum=3):
    return [0]+list(range(minimum,n+1))

def var(a,b,h,n):
    assert 0<=a<=n and 0<=b<=n and max(0,a+b-n)<=h<=min(a,b)
    if b<a:a,b=b,a
    if a==0 and b in (n,0) or a==n:return ()
    if a==0 or a==b==h:return (b,)
    if b==n:return (a,)
    return (a,b,h)

def point(a,b,h,n):
    return {var(a,b,h,n):1}

def intersects(a,b,n):
    return range(max(0,a+b-n),min(a,b)+1)

def rows(n,minimum,threshold):
    T=sizes(n,minimum)
    def gated(r,t):
        yield t
        yield plus((1,r),(-1,t))
    for a in T:
        x=point(a,0,0,n)
        for b in T:
            for h in intersects(a,b,n):
                y=point(b,0,0,n)
                z=point(a,b,h,n)
                yield plus((1,z),(-1,x))
                yield plus((1,x),(1,y),(-1,z),(-1,constant(1)))
                yield plus((1,z),(-1,point(a,a+b-h,a,n)))
        for inside in (0,1):
            if a==0 and inside or a==n and not inside:continue
            r=Counter({():1})
            t=Counter(x)
            for b in T:
                for h in intersects(a,b,n):
                    cnt=comb(a,h)*comb(n-a,b-h)
                    hit=cnt*h//a if inside else cnt*(b-h)//(n-a)
                    r[var(b,0,0,n)]+=2*hit-cnt
                    t[var(a,b,h,n)]+=2*hit-cnt
            yield from gated(r,t)
        if threshold:
            r=Counter({():threshold})
            t=Counter({var(a,0,0,n):threshold})
            for b in T:
                r[var(b,0,0,n)]-=comb(n,b)
                for h in intersects(a,b,n):
                    t[var(a,b,h,n)]-=comb(a,h)*comb(n-a,b-h)
            yield from gated(r,t)
        for j in range(minimum+1,n+1):
            for i in range(minimum,j):
                u=cap(i,j-1)
                v=cap(i,j)-u
                r=plus((comb(j,i),point(i,0,0,n)),(-u,constant(1)),(-v,point(j,0,0,n)))
                for h in intersects(a,j,n):
                    t=Counter(plus((-u,x),(-v,point(a,j,h,n))))
                    for l in intersects(i,h,j):
                        t[var(a,i,l,n)]+=comb(h,l)*comb(j-h,i-l)
                    yield from gated(r,t)
        if not a:continue
        # Traces on the anchor with fixed exterior E of size e.
        for e in range(n-a+1):
            def trace(i):
                if 0<e+i<minimum:return {}
                return point(a,e+i,i,n)
            for i in range(1,a):
                yield plus((comb(a,i)*(a-i),trace(i)),(-i*comb(a,i+1),trace(i+1)),(-comb(a,i+1),trace(a)))
        # Principal filter at the anchor.
        for i in range(1,n-a):
            yield plus((comb(n-a,i)*(n-a-i),point(a,a+i,a,n)),(-i*comb(n-a,i+1),point(a,a+i+1,a,n)),(-comb(n-a,i+1),x))

def model(n,minimum,threshold):
    for r in rows(n,minimum,threshold):
        r={z:v for z,v in r.items() if v}
        if not r or max(r.values())<=0:continue
        g=reduce(gcd,r.values(),0)
        yield {z:v//g for z,v in r.items()}
