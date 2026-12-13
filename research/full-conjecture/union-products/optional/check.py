"""Integer checks for products of blocks with one optional point."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, product
from math import prod
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Enable assertions")


def subsets(s):
    x = s
    while x:
        yield x
        x = (x-1) & s
    yield 0


def bits(s):
    while s:
        yield s & -s
        s &= s-1


@cache
def events(s):
    if not s:
        return (frozenset(), frozenset([0]))
    i = s & -s
    small = events(s-i)
    return tuple(lo | frozenset(x+i for x in hi)
                 for lo in small for hi in small if lo <= hi)


def block(s, z, event):
    return (tuple(subsets(s)) + tuple(z+x for x in event),
            {**{i: (2,1) for i in bits(s)}, z: (2**s.bit_count()+len(event), 2**s.bit_count())})


@cache
def generate(v):
    if not v:
        return {((0,), ())}
    i = v & -v
    out = set()
    for f, w in generate(v-i):
        out.add((f, w))
        out.add((tuple(x+i for x in f), w))
    for r in subsets(v-i):
        for z in bits(r+i):
            s = (r+i)-z
            for e in events(s):
                if not e and not s:
                    continue
                if s and (not e or len(e)==2**s.bit_count()):
                    continue  # Cartesian products of single points
                b, bw = block(s, z, e)
                for f, w in generate(v-i-r):
                    rows = tuple(sorted(x+y for x in b for y in f))
                    weights = {**bw, **dict(w)}
                    out.add((rows, tuple(sorted(weights.items()))))
    return out


def inspect(item):
    f, w = item
    assert all(x | y in f for x in f for y in f)
    assert prod(Fraction(*r) for i,r in w)==len(f)
    return f, w, {i: sum(not x&i for x in f) for i in bits(15)}


def verify(a,b):
    f, w, q = a
    g, v, r = b
    n, m = len(f), len(g)
    u = len({x|y for x in f for y in g})
    left, right = u**(n*m), 1
    for weights, missing, multiplier in ((w,r,n),(v,q,m)):
        for i,(p,d) in weights:
            exponent = missing[i]*multiplier
            left *= d**exponent
            right *= p**exponent
    assert left >= right, (a,b)
    return int(left==right)


def covariance(s,t):
    u = s | t
    m = 2**u.bit_count()
    case = 0
    for e,f in product(events(s),events(t)):
        a = {x for x in subsets(u) if x&s in e}
        b = {x for x in subsets(u) if x&t in f}
        c = m*len(a&b)-len(a)*len(b)
        assert c>=0
        for h in (a,b):
            influences = sum((x-i) not in h for x in h for i in bits(x&s&t))
            assert 2*c <= m*influences
        case += 1
    return case


def closed(n):
    if n==0:
        return [(), (0,)]
    prev = closed(n-1)
    return [a+tuple(x+2**(n-1) for x in b) for a,b in product(prev,repeat=2)
            if all(x|y in b for x in a for y in b)]


def arbitrary_partner(b,s):
    d, n = 2**s, len(b)
    m = d+1
    f = list(range(d))+[2*d-1]
    u = len({x|y for x in f for y in b})
    a = sum(s-(x&(d-1)).bit_count() for x in b)
    k = sum(not x&d for x in b)
    left = u**(2*m*n)*d**(2*m*k)
    right = n**(2*m*n)*2**(2*m*a)*m**(2*m*k)
    for mask, power in ((d-1,d), (2*d-1,2)):
        left *= prod(v**(v*power) for v in Counter(x&~mask for x in b).values())
    assert left>=right, (b,s)
    return int(left==right)


def main():
    families = list(map(inspect,generate(15)))
    pairs = equal = 0
    for a,b in combinations_with_replacement(families,2):
        equal += verify(a,b)
        pairs += 1
    print("Four-point weighted families",len(families),"pairs",pairs,"tight",equal)
    cases = sum(covariance((1<<s)-1, ((1<<t)-1)<<(s-k))
                for s in range(5) for t in range(s+1) for k in range(t+1))
    print("Increasing event pairs with up to four arguments each", cases)


    for a in range(1,12):
        assert (a+1)**(2*a+2)*2**(6*a) > a**a*3**(6*a)
    assert 12*2**6>3**6
    partners = [f for f in closed(4) if f]
    assert len(partners)==4959
    equal = sum(arbitrary_partner(f,s) for f in partners for s in range(4))
    print("Scalar checks",12,"arbitrary partner comparisons",4*len(partners),"tight",equal)


if __name__=="__main__":
    main()
