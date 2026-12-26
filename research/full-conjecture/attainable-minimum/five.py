"""Read enumerate.cpp output. Use exact multinomial recursion on sets of types."""
from collections import Counter
from math import gcd
from functools import reduce
from sys import stdin
from check import lower_log


def sign(coeff):
    # Remove exact cancellations first, including multiplicative ties.
    free = Counter()
    for k,v in coeff.items():
        for p in (2,3,5,7):
            while k%p == 0:
                free[p] += v
                k //= p
        assert k == 1
    if not any(free.values()):
        return 0
    g = reduce(gcd, free.values())
    d = {p:v//g for p,v in free.items() if v}
    w = sum(v*lower_log(k) for k,v in d.items())
    assert abs(w) > 2*sum(map(abs,d.values()))
    return (w>0)-(w<0)


def verify(line):
    u,a,b,c,r,x,y,t,num = map(int,line.split())
    if not (0 < r <= t <= min(x,y) <= max(x,y) <= c):
        raise ValueError(line)
    counts = [u,a,b,c]
    m = sum(counts)
    size = [u,a,b,r,c,x,y,t]
    old = [1]+[0]*7
    for s in range(1,17):
        new = [0]*8
        for code, n in enumerate(old):
            for bit, k in zip((0,1,2,4),counts):
                new[code|bit] += k*n
        old = new
        assert sum(old) == m**s
        out = Counter()
        for k,n in zip(size,old):
            out[k] += n
        if s == 1:
            f = out
            continue
        if s == 2:
            two = out
            d = Counter({t:m*m})
            d.subtract(two)
            which = sign(d)
            if a>=b>=u:
                d = Counter({k:7*m*n for k,n in f.items()})
                d[t] += m*m
                d.subtract({k:8*n for k,n in out.items()})
                assert sign(d)>=0
            continue
        d = (Counter({t:m**s}) if which >= 0
             else Counter({k:n*m**(s-2) for k,n in two.items()}))
        d.subtract(out)
        assert sign(d) >= 0
        d = Counter({k:(s-2)*m**(s-1)*n for k,n in f.items()})
        d.update({k:(15-s)*m**(s-2)*n for k,n in two.items()})
        d.subtract({k:13*n for k,n in out.items()})
        assert sign(d) >= 0
    return num, which, r<c, r<t


if __name__ == '__main__':
    assert __debug__
    print('Five labelled points, families containing empty:',int(next(stdin)))
    totals = Counter()
    for line in stdin:
        n,w,proper,transient = verify(line)
        totals['eligible'] += n
        totals['profiles'] += 1
        totals[('tie','limit','pair')[w]] += n
        totals['proper AB'] += n*proper
        totals['AB strictly inside ABC'] += n*transient
    print(dict(totals))
    print('Orders 2..16 OK')
