"""Exact common-partner eliminations. Python 3.10 or later. No solver needed."""
from functools import cache
from itertools import permutations
from pathlib import Path
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")

BITS = (1, 2, 4, 8)
PERMS = [tuple(sum(p[i] for i in range(4) if s >> i & 1) for s in range(16))
         for p in permutations(BITS)]


def families(n):
    if not n:
        return [(), (0,)]
    sub = families(n-1)
    return [a+tuple(x+(1 << (n-1)) for x in b) for a in sub for b in sub
            if all(x | y in b for x in a for y in b)]


F = {sum(1 << x for x in a): a for a in families(4) if len(a) > 1}
IMAGE = {a: tuple(sum(1 << p[x] for x in f) for p in PERMS) for a, f in F.items()}


@cache
def splits(a):
    return [(i,tuple(x for x in F[a] if not x & i),tuple(x for x in F[a] if x & i))
            for i in BITS if 0 < sum(bool(x & i) for x in F[a]) < len(F[a])]


def count(f, b):
    return len({x | y for x in f for y in b})


def ratios(a, b):
    """exp(|A||B| times each directional split score), without cancelling."""
    A, B = F[a], F[b]
    m, n = len(A), len(B)
    whole = count(A,B)**(m*n)
    for i, left, right in splits(a):
        u,v = len(left),len(right)
        missing = sum(not x & i for x in B)
        yield (whole * (u**u*v**v)**missing,
               (count(left,B)**u * count(right,B)**v)**n * m**(m*missing))


def pair_images(a,b):
    return {(min(x,y),max(x,y)) for x,y in zip(IMAGE[a],IMAGE[b])}


def apply_vertex(live,a):
    for x in set(IMAGE[a]):
        live.remove(x)


def apply_pair(adj,a,b):
    for x,y in pair_images(a,b):
        if x == y:
            for v in list(adj[x]):
                adj[v].discard(x)
            adj[x].clear()
        else:
            adj[x].remove(y)
            adj[y].remove(x)


def verify(live,a,b,z):
    assert len(z) == len(splits(a)) + (len(splits(b)) if b!=a else 0)
    assert min(z)>=0 and max(z)>0
    for t in live:
        data = list(ratios(a,t))
        if b!=a:
            data.extend(ratios(b,t))
        assert prod(p**k for k,(p,q) in zip(z,data) if k) >= prod(
                    q**k for k,(p,q) in zip(z,data) if k), (a,b,t,z)


def replay():
    assert len(F)==4943
    live=set(F)
    adj=None
    vertices=pairs=tests=0
    largest=0
    for line in Path(__file__).with_name("cuts.txt").read_text().splitlines():
        if line=="pairs":
            assert adj is None
            adj={a:set(live) for a in live}
            print("After individual cuts",len(live),"families")
            continue
        a,b,*z=map(int,line.split())
        largest=max(largest,max(z))
        if adj is None:
            assert a==b and a in live
            verify(live,a,b,z)
            tests+=len(live)
            apply_vertex(live,a)
            vertices+=1
        else:
            assert b in adj[a] and a in adj[b]
            partners=adj[a]&adj[b]
            verify(partners,a,b,z)
            tests+=len(partners)
            apply_pair(adj,a,b)
            pairs+=1
    assert adj is not None and not any(adj.values())
    print("Labelled inputs",len(F),"individual cuts",vertices,"compatibility cuts",pairs)
    print("Partner tests",tests,"largest coefficient",largest,"survivors",0)


if __name__=='__main__':
    replay()
