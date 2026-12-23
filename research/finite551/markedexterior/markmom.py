"""Include known triple extensions in the marked pair counts."""
from collections import Counter,defaultdict
from flag4 import sub,D,vol,X,H,joint,plus,common
from bands import Yentry
from math import comb
from shapes import equality
def extension(b,l,present):
    # probability with one specified position in block l both addable to T and in B (or outside)
    a=[3,0,0,0];a[l]=1
    h=[b[0],0,0,0];h[l]=int(present)
    return joint(tuple(a),tuple(h),tuple(x-z for x,z in zip(b,h)))
def markmom():
    parts=defaultdict(Counter)
    for b in sub(D):
        s=sum(b);j=b[0];w=3*vol(D,b)
        if s==1 or s==2:continue
        for l in range(1,4):
            for e in range(2):
                c=b[l] if e else D[l]-b[l]
                if c:
                    p=extension(b,l,e)
                    parts[s,j,e,1].update(plus((w*c,p)))
                    parts[s,j,e,0].update(plus((w*c,X(b)),(-w*c,p)))
    for (s,j,e,z),P in parts.items():
        Q=Counter()
        for d in range(13):
            for t in range(d+1):
                i=s-j-t
                if i<0 or i>12-d or (i==1 and not t):continue
                m=(t if e else d-t)if z else (i if e else 12-d-i)
                Q.update(plus((455*m,Yentry(3,3,d,i,t,j))))
        u=plus((1,P),(-1,Q))
        if u:yield u

def split(lo,hi):
    pooled=defaultdict(Counter)
    for d in range(7):
        sizes=(3,3,3,d,6-d)
        def Y(v):
            j,b,c,t,u=v
            return {(384,d,j,min(b,c),max(b,c),t,u):1}
        P=Y((0,0,0,0,0))
        N=defaultdict(Counter)
        R=[Counter()for _ in sizes]
        for v in sub(sizes):
            j,b,c,t,u=v
            a=sum(v)
            y=Y(v)
            n=vol(sizes,v)
            N[a].update(plus((n,y)))
            for i,(z,m)in enumerate(zip(v,sizes)):
                R[i].update(plus((n*(2*z-m),y)))
            if b>c:continue
            emit=(j,b,c,t+u)
            w=comb(d,t)*comb(6-d,u)
            for k,m in enumerate((1,t,d-t)):pooled[emit,k].update(plus((w*m,y)))
            if a<=3 or a==15:
                ok=not a or a==15 or a==3 and max(v[:3])==3
                yield from equality(plus((1,y),(-int(ok),P)))
            else:yield plus((1,y),(-1,P))
            if j==3 and not c and u==1 and not t:
                # A nonaddable exterior singleton.
                yield y
            for i in range(3):
                if v[i]<3:
                    z=list(v);z[i]=3
                    yield plus((1,y),(-1,Y(z)))
            if j==3 and t<d:yield plus((1,y),(-1,Y((j,b,c,t+1,u))))
            if a>=4:
                r=[(-1,P),(1-a,y)]
                for i,z in enumerate(v):
                    if z:
                        f=list(v);f[i]-=1
                        r.append((z,Y(f)))
                yield plus(*r)
            for i in range(3):
                if v[i]:continue
                def trace(h):
                    q=list(v);q[i]=h
                    return Y(q)
                yield plus((3,trace(1)),(-3,trace(2)),(-1,trace(3)))
                yield plus((6,trace(1)),(-3,trace(2)),(-3,trace(3)))
        yield from common(lo,hi,P,zip(sizes,R),N)
    for (b,k),p in pooled.items():
        z=b[3]
        m=(1,z,6-z)[k]
        if not m:continue
        ref=extension(b,3,k==1) if k else X(b)
        yield from equality(plus((1,p),(-comb(6,z)*m,ref)))

def marked(lo,hi):
    yield from markmom()
    seen=set()
    for row in split(lo,hi):
        key=tuple(sorted(row.items()))
        if key in seen or not row:continue
        seen.add(key)
        yield row

def marked_sections(rays):
    for d in range(7):
        for t in range(d+1):
            for u in range(7-d):
                for fixed in range(4):
                    for profile in (0,1):
                        for ray in rays:
                            z=Counter()
                            for a in range(4):
                                for b in range(4):
                                    if not a+b:continue
                                    l,h=min(a,b),max(a,b)
                                    c=ray[h*(h+1)//2+l-1]*comb(3,a)*comb(3,b)
                                    j,x,y=(fixed,a,b) if profile==0 else (a,b,fixed)
                                    z[384,d,j,min(x,y),max(x,y),t,u]+=c
                            row={k:c for k,c in z.items()if c}
                            if row:yield row
