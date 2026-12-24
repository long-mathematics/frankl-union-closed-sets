"""Integer certificate for the count on twelve points. Python 3.10+."""
from collections import Counter
from functools import cache
from math import comb
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
HERE = Path(__file__).resolve().parent
MINIMUM = (0, 3, 6, 7, 9, 10, 11)
FREE = (0, 1, 2, 2, 3, 4, 4, 4, 5, 5, 5, 5, 6)


def ranks(n):
    return [0, *range(3, n+1)]


def overlaps(a, b, n):
    return range(max(a+b-n, 0), min(a, b)+1)


@cache
def pair(path, a=0, b=0, h=0):
    """Path probability times joint membership of two specified sets."""
    n = path[-1]
    assert a in ranks(n) and b in ranks(n) and h in overlaps(a,b,n)
    if a > b:
        a,b = b,a
    if a == b == h:
        a,h = 0,0
    if b == n:
        a,b,h = 0,a,0
    if len(path) == 1 and b == 0:
        return ()
    if len(path) > 1 and path[-2] == n+1:
        if a == 0:
            return pair(path[:-1], b, n, b)
        if a+b-h == n:
            return pair(path[:-1], a,b,h)
    return path,a,b,h


def line(*terms):
    z = Counter()
    for weight,key in terms:
        z[key] += weight
    return {k:v for k,v in z.items() if v}


def pairs(n):
    for b in ranks(n):
        for a in ranks(b):
            for h in overlaps(a,b,n):
                if a == b == h and a:
                    continue
                yield a,b,h


def transitions(path):
    n = path[-1]
    for a,b,h in pairs(n-1):
        t = a+b-h
        eq = [(-comb(n-1,t),pair(path,a,b,h))]
        for j in ranks(n-1):
            if j >= t:
                eq.append((comb(j,t),pair(path+(j,),a,b,h)))
        yield line(*eq)
        yield line(*[(-w,k) for w,k in eq])


def profiles(r, tau):
    """Enumerate minimal required extensions after fixing the first two levels."""
    assert (r,tau) in ((4,3),(5,3),(6,4))
    masks = range(1, 1 << r)
    pairs = [x for x in masks if x.bit_count() == 2]
    b = r-tau+1
    assert b in (2,3)
    found = set()
    for d in range(r+1):
        fixed = {1 << i for i in range(d)}
        free = []
        for x in pairs:
            if x < 1 << d or (b == 2 and not x & ((1 << d)-1)):
                fixed.add(x)
            else:
                free.append(x)
        for choice in range(1 << len(free)):
            rows = fixed.union(x for i,x in enumerate(free) if choice >> i & 1)
            if b == 3:
                for x in masks:
                    if x.bit_count() == 3 and not any(y | x == x for y in rows):
                        rows.add(x)
            counts = [0]*r
            for x in masks:
                union = 0
                for y in rows:
                    if y | x == x:
                        union |= y
                if union == x:
                    counts[x.bit_count()-1] += 1
            found.add(tuple(counts))
    return found


def extensions(path,t,prices):
    n = path[-1]
    for a in range(3,n):
        r = n-a
        need = t-a+FREE[a]
        if need <= 0:
            continue
        assert need <= r
        def ext(i):
            return pair(path,a,a+i,a)
        for j in range(1,need+1):
            u = r-need+j
            yield line((2**j-1,ext(0)), *[(-comb(u,i),ext(i)) for i in range(1,u+1)])
        for b in range(max(a+1,n-t+1),n):
            u = MINIMUM[t-n+b]
            if u > a:
                yield line((1,ext(0)), *[(-comb(b-a,i-a),ext(i-a)) for i in range(u,b+1)])
        for j in range(2,r+1):
            for u in range(j-1,r):
                slope = comb(u,j-1)
                yield line((slope*r,ext(1)),(-comb(r,j),ext(j)),(comb(u,j)-u*slope,ext(0)))
        b = r-need+1
        if b >= 2:
            def g(d):
                return comb(r-d,b)+comb(d,b)
            for u in range(r):
                slope = g(u+1)-g(u)
                yield line((g(u)-u*slope,ext(0)),(r*slope,ext(1)),
                           *[(-comb(r,i)*comb(r-i,b-i),ext(i)) for i in range(2,b+1)])
        for cost,*weights in prices.get((r,need),[]):
            yield line((cost,ext(0)), *[(-comb(r,i)*v,ext(i)) for i,v in enumerate(weights,1)])


def restrictions(path,t):
    n = path[-1]
    for a in ranks(n-1):
        P = pair(path,0,a)
        for b in range(n-t+1,n):
            d = t-n+b
            for h in overlaps(a,b,n):
                for u,lower in [(3,2**d-1),(MINIMUM[d],1)]:
                    yield line((lower,P), *[(-comb(h,k)*comb(b-h,i-k),pair(path,a,i,k))
                               for i in range(u,b+1) for k in overlaps(i,h,b)])


def system(prices, path=(12,)):
    n = path[-1]
    t = 7-len(path)
    P = pair(path)
    if n < MINIMUM[t]:
        yield {P:1}
        return
    yield from transitions(path)
    yield line((comb(n,3),pair(path,0,3)), (-(n//2),P))
    for a,b,h in pairs(n-1):
        v = pair(path,a,b,h)
        for i in (a,b):
            yield line((1,v),(-1,pair(path,0,i)))
            yield line((1,v),(-1,pair(path,i,a+b-h,i)))
        yield line((1,v),(-1,P))
    yield from restrictions(path,t)
    yield from extensions(path,t,prices)
    if t > 2:
        for i in ranks(n-1):
            yield from system(prices,path+(i,))


def objective():
    return line(*[(comb(12,j),pair((12,),0,j)) for j in range(3,13)])


def load():
    data = json.loads((HERE/'prices.json').read_text())
    return {(r,t):rows for r,t,rows in data}


def verify():
    prices = load()
    for (r,t),rows in prices.items():
        actual = profiles(r,t)
        for cost,*weights in rows:
            assert len(weights) == r
            assert all(type(w) is int and w >= 0 for w in [cost,*weights])
            assert min(sum(x*w for x,w in zip(v,weights)) for v in actual) >= cost
        print("Extensions", r, t, "profiles", len(actual), "prices", len(rows))
    weights = dict(json.loads((HERE/'weights.json').read_text()))
    scale = 10**15
    result = Counter({k:scale*v for k,v in objective().items()})
    used = 0
    for j,row in enumerate(system(prices)):
        w = weights.pop(j,0)
        assert type(w) is int and w >= 0
        if w:
            used += 1
            for k,v in row.items():
                assert type(v) is int
                result[k] += w*v
    assert not weights
    lower = result[()] + sum(min(0,v) for k,v in result.items() if k)
    print("Nonzero multipliers",used)
    print("Lower bound",lower,"/",scale)
    assert lower > 189*scale
    print("Nonempty members before adjoining the top: at least 189")


if __name__ == "__main__":
    verify()
