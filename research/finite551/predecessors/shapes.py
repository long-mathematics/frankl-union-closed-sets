"""Single-set orbit constraints for the six possible triple layers."""
from limits import *
from itertools import product
from math import prod
from collections import defaultdict
def equality(z):
    if z:
        yield z
        yield plus((-1,z))
def models():
    # Sizes of blocks and sets of block indices forming each triple
    for j in range(4):
        yield [3]*j+[15-3*j], [(i,)for i in range(j)]
    for t in (1,2):
        yield [t,3-t,3-t,9+t], [(0,1),(0,2)]

def shape_rows(lo,hi):
    totals=defaultdict(Counter)
    forces=defaultdict(Counter)
    for label,(D,B) in enumerate(models()):
        def key(s):
            if label<4:
                return (380,label,*sorted(s[:-1]),s[-1])
            return (380,label,s[0],min(s[1:3]),max(s[1:3]),s[-1])
        def X(s):return {key(s):1}
        H=X([0]*len(D))
        def fill(s,b):
            return tuple(d if i in b else u for i,(d,u) in enumerate(zip(D,s)))
        def volume(s):return prod(comb(d,u)for d,u in zip(D,s))
        def sub(s):return product(*(range(u+1)for u in s))
        used=set()
        counts=defaultdict(Counter)
        degree=[Counter()for _ in D]
        for s in sub(D):
            a=sum(s)
            x=key(s)
            w=volume(s)
            totals[a,-1][x]+=w
            counts[a][x]+=w
            add=set()
            for b in B:
                h=sum(s[i]for i in b)
                totals[a,h][x]+=w
                if h==2:add.add(next(i for i in b if s[i]<D[i]))
            forces[a,len(add)][x]+=w
            for z,d,u in zip(degree,D,s):z[x]+=w*(2*u-d)
            if x in used:continue
            used.add(x)
            if a<=3 or a==15:
                isrow=a in (0,15) or a==3 and any(fill(s,b)==s for b in B)
                yield from equality(plus((1,X(s)),(-int(isrow),H)))
            else:
                yield plus((1,X(s)),(-1,H))
            for b in B:
                if fill(s,b)!=s:
                    yield plus((1,X(s)),(-1,X(fill(s,b))))
            if a>=4:
                z=[(-1,H),(1-a,X(s))]
                for i,u in enumerate(s):
                    if u:
                        k=list(s);k[i]-=1
                        z.append((u,X(k)))
                yield plus(*z)
                for t in range(3,min(6,a-1)+1):
                    m=cap(t,a-1)
                    z=[(-m,H),(m-cap(t,a),X(s))]
                    for y in sub(s):
                        if sum(y)==t:
                            z.append((prod(comb(u,v)for u,v in zip(s,y)),X(y)))
                    yield plus(*z)
            for b in B:
                if len(b)!=1:continue
                i=b[0]
                if s[i]:continue
                def trace(j):
                    k=list(s);k[i]=j
                    return X(k)
                yield plus((3,trace(1)),(-3,trace(2)),(-1,trace(3)))
                yield plus((6,trace(1)),(-3,trace(2)),(-3,trace(3)))
        for d,z in zip(D,degree):
            yield plus((1,z),(d,H))
        mass=plus(*[(1,z)for z in counts.values()])
        yield plus((lo,H),(-1,mass))
        yield plus((-hi,H),(1,mass))
        yield plus((12,H),(-1,counts[14]))
        yield plus((1,counts[4]),(-68,H))
        yield plus((165,H),(-10,counts[14]),*[(2*i-15,z)for i,z in counts.items()])
    for a in sizes(15,3):
        yield from equality(plus((1,totals[a,-1]),(-comb(15,a),{var(0,a,0,15):1})))
        for h in intersects(3,a,15):
            yield from equality(plus((1,totals[a,h]),(-comb(15,a)*comb(a,h)*comb(15-a,3-h),{var(3,a,h,15):1})))
        if 3<=a<15:
            for j in range(1,min(3,15-a)+1):
                yield plus(*[(1,forces[a,b])for b in range(j,4)],
                           *[(-comb(15,a),{(301,(15,),a,1,d):1})for d in range(j,16-a)])
