"""Membership probabilities for four or five disjoint triples."""
from collections import Counter
from math import comb
from functools import cache

GROUND=range(1<<15)

def block(x,j):
    return (x>>(3*j))&7

def orbit(data,k):
    return tuple(sorted(data[:k]))+tuple(data[k:])

@cache
def shape(x,k):
    return orbit([block(x,j).bit_count() for j in range(5)],k)

def base(t,k):
    if (k==5 or t[4]==0) and all(v in (0,3) for v in t):return ()
    if t==(3,)*5 or k==5 and t.count(3)==4:return ()
    if sum(t)<=3:return None
    return t

def joint(A,x,k):
    return orbit([(block(A,j).bit_count(),block(x,j).bit_count(),block(A&x,j).bit_count())
                  for j in range(5)],k)

def pair(u,k):
    return (9,)+min(u,orbit([(b,a,h) for a,b,h in u],k))

def row(*terms):
    z=Counter()
    for w,key in terms:
        if key is not None:z[key]+=w
    return {k:v for k,v in z.items() if v}

def local():
    # 1 - number of the two other points - indicator of the special singleton.
    for j in range(3):
        yield [1-sum((x>>i)&1 for i in range(3) if i!=j)-int(x==1<<j) for x in range(8)]
    for w in ([0,1,-1,-1],[0,2,-1,-3]):
        yield [w[x.bit_count()] for x in range(8)]

def anchor(A,k,types,bounds,audit):
    B=[base(shape(x,k),k) for x in GROUND]
    a=B[A]
    assert a
    signatures=[joint(A,x,k) for x in GROUND]
    def product(x):
        if B[x] is None:return None
        if B[x]==() or A==x:return a
        return pair(signatures[x],k)
    F=[product(x) for x in GROUND]
    reps={u:x for x,u in enumerate(signatures)}
    if k==4 and not audit:
        co=[32767^(1<<j) for j in range(15)]
        yield row((12,a),*[(-1,F[x]) for x in co])
        yield row((12,()),(-12,a),*[(-1,B[x]) for x in co],*[(1,F[x]) for x in co])
        for s in range(8):
            yield row((1,()),*[(-1,B[4088|s|(m<<12)]) for m in range(8)])
    if not audit:
        for sign,H in bounds:
            yield row((-H*sign,a),*[(sign,y) for y in F])
            yield row((-H*sign,()),(H*sign,a),*[(sign,y) for y in B],*[(-sign,y) for y in F])
        for j in range(15):
            vals=[2*((x>>j)&1)-1 for x in GROUND]
            yield row((1,a),*zip(vals,F))
            yield row((1,()),(-1,a),*zip(vals,B),*zip([-v for v in vals],F))
    for x in reps.values():
        yield row((1,F[x]),(-1,B[x]))
        yield row((1,F[x]),(-1,a))
        yield row((-1,F[x]),(1,a),(1,B[x]),(-1,()))
        y=A|x
        yield row((1,F[x]),(-1,F[y]))
        if y not in (A,x) and B[y]!=() and B[x] and (B[x] in types or B[y] in types):
            yield row((1,F[x]),(-1,pair(joint(y,x,k),k)))
        for j in range(k):
            y=x|(7<<(3*j))
            yield row((1,F[x]),(-1,F[y]))
            yield row((1,B[x]),(-1,B[y]),(-1,F[x]),(1,F[y]))
    seen=set()
    for j in range(k):
        mask=7<<(3*j)
        for x in GROUND:
            if x&mask:continue
            sig=(block(A,j).bit_count(),signatures[x])
            if sig in seen:continue
            seen.add(sig)
            ids=[x|(s<<(3*j)) for s in range(8)]
            for w in local():
                z=row(*[(v,F[y]) for v,y in zip(w,ids)])
                yield z
                yield row(*[(v,B[y]) for v,y in zip(w,ids)],*[(-v,key) for key,v in z.items()])

def rows(k,anchors,bounds,audit=False):
    assert k in (4,5) and all(A in GROUND for A in anchors)
    types=set(shape(A,k) for A in anchors)
    seen=set()
    for A in anchors:
        for z in anchor(A,k,types,bounds,audit):
            t=tuple(sorted(z.items()))
            if t and t not in seen:
                seen.add(t)
                yield z
