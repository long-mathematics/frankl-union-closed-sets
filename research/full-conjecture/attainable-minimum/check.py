"""Independent integer checks for the two marked coordinates. Python 3.10+."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod, gcd
from functools import reduce, cache


@cache
def lower_log(k):
    # Error below 2^-80 for the range used here.
    a = k.bit_length()-1
    def series(t):
        assert 0 <= t <= Q(1,3)
        return 2*sum(t**i/i for i in range(1,61,2))
    assert a < 20
    return int((a*series(Q(1,3))+series(Q(k-2**a,k+2**a)))*2**81)


def cmp_log(d):
    # Sign of sum d[k] log k, with integer coefficients.
    w = sum(v*lower_log(k) for k,v in d.items())
    if abs(w) > 2*sum(map(abs,d.values())):
        return (w>0)-(w<0)
    g = reduce(gcd, d.values()) or 1
    pos = prod(k**(v//g) for k, v in d.items() if v > 0)
    neg = prod(k**(-v//g) for k, v in d.items() if v < 0)
    return (pos > neg) - (pos < neg)


def join(X, Y):
    return frozenset(x | y for x in X for y in Y)


def layers(F):
    return tuple(frozenset(z for z in F if z & 3 == i) for i in range(4))


def profile(F, stop):
    U, A, B, C = blocks = layers(F)
    t = len(join(join(A, C), B))
    m = len(F)
    f = Counter()
    for X in blocks:
        f[len(X)] += len(X)
    laws = Counter({frozenset([0]): 1})
    cache = {}
    for s in range(1, stop + 1):
        nxt = Counter()
        for X, v in laws.items():
            for Y in blocks:
                if (X, Y) not in cache:
                    cache[X,Y] = join(X,Y)
                nxt[cache[X,Y]] += v*len(Y)
        laws = nxt
        assert sum(laws.values()) == m**s
        out = Counter()
        for X, v in laws.items():
            out[len(X)] += v
        if s == 1:
            assert out == f
        if s == 2:
            two = out
            d = Counter({t:m*m})
            d.subtract(out)
            side = cmp_log(d)
            j = Counter({k:m*v for k,v in f.items()})
            j.subtract(out)
            assert cmp_log(j) >= 0
            if len(A) >= len(B) >= len(U):
                d = Counter({k:7*m*v for k,v in f.items()})
                d[t] += m*m
                d.subtract({k:8*v for k,v in out.items()})
                assert cmp_log(d) >= 0
        if s > 2:
            d = (Counter({t:m**s}) if side >= 0
                 else Counter({k:v*m**(s-2) for k,v in two.items()}))
            d.subtract(out)
            assert cmp_log(d) >= 0
            d = Counter({k:(s-2)*m**(s-1)*v for k,v in f.items()})
            d.update({k:(15-s)*m**(s-2)*v for k,v in two.items()})
            d.subtract({k:13*v for k,v in out.items()})
            assert cmp_log(d) >= 0
    return side


def small():
    counts = Counter()
    for bits in range(1, 1 << 16, 2):
        F = {x for x in range(16) if bits >> x & 1}
        if join(F,F) != F:
            continue
        counts['closed'] += 1
        u,a,b,c = map(len, layers(F))
        if min(u,a,b,c) == 0 or 2*(max(a,b)+c) > len(F) or a*b < u*c:
            continue
        counts['eligible'] += 1
        counts[('tie','limit','pair')[profile(F,5)]] += 1
        counts['proper AB'] += len(join(*layers(F)[1:3])) < c
    print('Four bits with fixed marks:', dict(counts))


def examples(N, transient):
    # First two bits are marks. P, Q, W are three disjoint chains.
    def chain(k,i):
        return ((1 << i)-1) << (2+k*N)
    P,Q0 = chain(0,N), chain(1,N)
    F = {chain(0,i) for i in range(N)}
    F.update(1 | P | chain(1,i) for i in range(N+1))
    F.update(2 | Q0 | chain(0,i) for i in range(N+1))
    if transient:
        F.update(3 | P | Q0 | chain(2,i) for i in range(N-1))
    else:
        for i in range(N//2+1,N+1):
            F.update((3 | P | chain(1,i), 3 | Q0 | chain(0,i)))
    assert join(F,F) == F
    U,A,B,C = layers(F)
    assert list(map(len,(U,A,B,C))) == [N,N+1,N+1,N-1]
    assert len(join(A,B)) == 1
    assert len(join(A,C)) == len(join(B,C)) == (N-1 if transient else N//2)
    assert len(join(join(A,B),C)) == (N-1 if transient else 1)
    return F


def sharp(N):
    seg = lambda i: (1 << i)-1
    P,r,s = seg(N),1<<N,2<<N
    joint = {P|r|s|(seg(i)<<(N+2)) for i in range(N)}
    parts = ({seg(i) for i in range(N+1)}, joint|{P|r},joint|{P|s},joint)
    F = {(z<<2)|i for i,H in enumerate(parts) for z in H}
    H = layers(F)
    assert len(F) == 4*N+3
    for i,j in product(range(4),repeat=2):
        assert join(H[i],H[j])==H[i|j]
    # Exact lower bound on D2 from the two-level trace table.
    m = len(F)
    old = Q(N,m)
    new = 2*old-old**2+2*Q(N+1,m)**2
    assert (new-old)*lower_log_ratio(N) >= Q(5,4*m)


def lower_log_ratio(n):
    return 2*Q(1,2*n+1)  # atanh first term for log((n+1)/n)


def curvature():
    count = 0
    for U,A,B,C in product(range(1,14), repeat=4):
        m = U+A+B+C
        if A*B < U*C or 2*(max(A,B)+C)>m:
            continue
        u,a,b,c = [Q(v,m) for v in (U,A,B,C)]
        z = (a+c)*(b+c)
        M = sum(1/v for v in (u,a,b,c))
        nu = (u*u, a*(2*u+a), b*(2*u+b), 2*c-c*c+2*a*b)
        raw = (1-4*u)*M + sum(v/w**2 for v,w in zip(nu,(u,a,b,c)))
        diff = raw-z*(M+1/c**2)
        assert diff == ((1-z)/u-2+(1-2*u-z)*(1/a+1/b)
                        +(2-2*u-z)/c+(z-c)/c**2)
        assert diff > 0
        # Independent exact check of D2 >= xy Dinf, scaled by m^3.
        coeff = Counter()
        for k,v in zip((U,A,B,C),nu):
            coeff[k] += int(m**3*(Q(k,m)*(1-z)-v))
        coeff[C] += int(m**3*z)
        assert cmp_log(coeff) >= 0
        x,y=a+c,b+c
        if x>=y and (y >= (1-x)/2 or (x>=Q(2,5) and y>=Q(6,25))):
            assert raw-(M+1/c**2)/8 > 0
            d = Counter()
            for k,v in zip((U,A,B,C),nu):
                d[k] += 7*m*k - int(8*m*m*v)
            d[C] += m*m
            assert cmp_log(d)>=0
        count += 1
    print('Positive tables with counts 1..13:', count)


def slope():
    rel = lambda s: 8*(Q(3,4)**s-2*Q(1,2)**s+Q(1,4)**s)
    v,s = max(((1-rel(s))/(s-2),s) for s in range(3,16))
    assert s == 12 and v < Q(1,13) and Q(1,14)<v
    print('Worst balanced slope:', v, 'at order', s)


if __name__ == '__main__':
    assert __debug__
    slope()
    curvature()
    small()
    for transient in (False,True):
        print('Transient' if transient else 'Persistent',
              'sign of J2 minus Jinf at N = 4,6,8,10,12:',
              [profile(examples(n,transient),4) for n in range(4,14,2)])
    for n in range(1,65):
        sharp(n)
    print('Third construction verified for N = 1..64')
    print('OK')
