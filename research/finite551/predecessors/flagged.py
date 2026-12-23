"""Rank tests conditional on the number of immediate predecessors."""
from limits import cap, comb, intersects, plus, sizes
from functools import cache
from pathlib import Path
import json
@cache
def hulls():
 return {int(i):fs for i,fs in json.loads(Path(__file__).with_name('hull.json').read_text()).items()}
def facts(a,f,t):
    # f(h) is mean count of traces on a intersecting in h, divided by binom(a,h)
    E=f(a)
    for h in range(a):
        yield plus((1,f(h)),(-1,E))
    if a<=5:
        for r in hulls()[a]:
            if max(r)<=0: continue
            yield plus(*[(w*comb(a,h),f(h))for h,w in enumerate(r,1)])
    else:
        for h in range(1,a-1):
            yield plus((h+1,f(h)),(-h,f(h+1)),(-1,E))
    if t:
        # missing predecessor positions: union with each predecessor of anchor forces
        # trace of size a-1 unless already containing that point
        for h in range(a-1):
            # count h-traces when exactly z of t forced predecessors are present
            # must contain t-z positions -> <= C(a-t+z,h-t+z)
            if h>=t:continue
            yield plus((t-h,f(h)),(-a,f(a-1)))
        # convex chord from zero to t on forced positions
        for h in range(1,a-1):
            yield plus((t*comb(a,h),f(h)),(-t*comb(a-t,h-t)if h>=t else 0,E),(-a*(comb(a,h)-(comb(a-t,h-t) if h>=t else 0)),f(a-1)))
def flagged():
 for a in range(4,15):
    r=15-a
    for t in range(cap(a-1,a)+1):
        H=plus(*[(1,{(310,a,d,t):1})for d in range(r+1)])
        def P(j,h):
            b=j+h
            if b in (1,2):return {}
            if b in (0,15) or (b==a and h==a):return H
            return {(321,a,b,h,t):1}
        for j in range(r+1):
            yield from facts(a,lambda h:P(j,h),t)
            if j<r and j>0:
                yield plus((j+1,P(j,a)),(-j,P(j+1,a)),(-1,H))
        # fixed j=0 internal predecessor count; j=1 external d
        yield plus((a,P(0,a-1)),(-t,H))
        yield plus((-a,P(0,a-1)),(t,H))
        ext=plus(*[(d,{(310,a,d,t):1})for d in range(1,r+1)])
        yield plus((r,P(1,a)),(-1,ext))
        yield plus((-r,P(1,a)),(1,ext))
        for b in (3,4):
            z=plus(*[(comb(a,h)*comb(r,b-h),P(b-h,h))for h in intersects(a,b,15)])
            yield plus((1,z),(-(3 if b==3 else 68),H))
        yield plus((12,H),(-a,P(r,a-1)),(-r,P(r-1,a)))
        for b in range(3,min(a,8)):
            yield plus((comb(a,b),P(0,b)),(-cap(b,a),H))
def rows_added():
 for row in flagged():
    if row: yield row

def more_flags():
    for a in range(4,15):
        r=15-a
        for t in range(cap(a-1,a)+1):
            H=plus(*[(1,{(310,a,d,t):1})for d in range(r+1)])
            def pair(h,j):
                b=h+j
                if b in (1,2):return {}
                if b in (0,15) or a==b==h:return H
                return {(321,a,b,h,t):1}
            def total(b):
                return plus(*[(comb(a,h)*comb(r,b-h),pair(h,b-h))for h in intersects(a,b,15)])
            yield plus((165,H),(-10,total(14)),*[(2*b-15,total(b))for b in sizes(15,3)])
            for j in range(2,r+1):
                yield plus(*[(comb(d,j),{(310,a,d,t):1})for d in range(j,r+1)],(-comb(r,j),pair(a,j)))
            for h in range(a):
                for j in range(r):
                    if h+j<3:continue
                    yield plus((j+1,pair(h,j)),(-j,pair(h,j+1)),(-1,H))
def newrows():
 yield from rows_added()
 yield from more_flags()
