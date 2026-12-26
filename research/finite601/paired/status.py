"""Pair counts conditioned on exact membership in the two sections."""
from sections import cell, comb, intersects, integer, plus, cache
from collections import Counter
@cache
def status(mask,a):
    c=Counter()
    if mask&1 and (not a or a>=3):
        c[1]+=1
        if a:c[0]-=1
    if mask&2 and a>=2:
        c[2]+=1
        if a>=3:c[0]-=1
    if mask&4 and a>=3:c[0]+=1
    return [(v,t) for t,v in c.items()if v]
def tags(hi,degree=True):
    for a in [0]+list(range(2,15)):
        for x in (1,2,4):
            if not status(x,a):continue
            # For each fixed anchor aggregate all choices of the second base.
            @cache
            def pair(y,b,h):
                if not (max(0,a+b-14)<=h<=min(a,b)):return {}
                return plus(*[(u*v,cell(hi,p,a,q,b,h))for u,p in status(x,a)for v,q in status(y,b)])
            def emit(row):
                w=integer(row)
                if w and max(w.values())>0:yield w
            ref=pair(1,0,0)
            for y in (1,2,4):
                if not status(y,a):continue
                diag=pair(y,a,a)
                yield from emit(plus((1,diag),(-int(x==y),ref)))
                yield from emit(plus((-1,diag),(int(x==y),ref)))
            # Strict degree cap on the points in A, or the other points off i
            for j in ([0,1] if degree else []):
                s=(a,14-a)[j]
                c=Counter({k:v*s for k,v in ref.items()})
                for b in range(15):
                    for h in intersects(a,b,14):
                        for y in (5,6):c.update(plus((2*(h,b-h)[j]-s,pair(y,b,h))))
                yield from emit(c)
            for b in range(15):
                for h in intersects(a,b,14):
                    e=b-h
                    for y in (1,2,4):
                        r=pair(y,b,h)
                        yield from emit(plus((-1,r)))
                    # If base B has a status in mask y, then A union B is forced to have one in mask z.
                    rules={1:[(1,5),(2,6),(4,4),(5,5),(6,6),(7,7)],2:[(7,6)],4:[(5,4),(7,6)]}
                    for y,z in rules[x]:
                        if b==a+e:continue
                        yield from emit(plus((1,pair(y,b,h)),(-comb(a,h),pair(z,a+e,a))))
            # Within the exterior of A each of the four indicated sections is union-closed.
            for y in (4,5,6,7):
                for e in range(15-a):
                    for h in range(1,a):
                        yield from emit(plus((a-h,pair(y,e+h,h)),(-h,pair(y,e+h+1,h+1)),(-comb(a,h+1)*comb(14-a,e),ref)))
