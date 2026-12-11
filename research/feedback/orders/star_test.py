#!/usr/bin/env python3
"""Integer replay of the three-leaf exclusion. Python 3.10+, no dependencies."""
from functools import cache
from fractions import Fraction
import sys

S = 10**12
C = 14
P = 16180339
R = 3819660
DEN = 10**7
assert P*P < DEN*(P+DEN)
assert (2*DEN-R)**2 > DEN*(3*DEN-R)
assert __debug__

@cache
def core(a,b):
    # ln(a/b) with 1 <= a/b <= 2, using atanh on [0,1/3].
    assert b <= a <= 2*b
    u = Fraction(a-b, a+b)
    v = 2*sum(u**j/j for j in range(1,31,2))
    err = 2*u**31/(31*(1-u*u))
    return int(S*v), int(S*(v+err))+1

@cache
def logpair(a):
    assert a > 0
    d = a.bit_length()-1
    l,h = core(2,1)
    p,q = core(a,1<<d)
    return p+d*l, q+d*h

def xl(a): return a*logpair(a)[0] if a else 0
def xh(a): return a*logpair(a)[1] if a else 0

@cache
def block_lower(a):
    # Empty row has exactly C^2 ordered mass.  The maximal row gets no input.
    corners = []
    for i in range(1,a+1):
        w = (min(i,a-1)+C-1)**2
        while len(corners) >= 2:
            j,b = corners[-1]
            k,d = corners[-2]
            if (w-b)*(j-k) > (b-d)*(i-j): break
            corners.pop()
        corners.append((i,w))
    lower = xl(C*C)
    for (i,u),(j,v) in zip(corners,corners[1:]):
        lower += (v-u)*(logpair(v-u)[0]-logpair(j-i)[1])
    return lower

@cache
def split(u,v):
    return xl(u+v)-xh(u)-xh(v)

@cache
def charge(q,j,d):
    if d == 1:
        assert j >= 2
        return min((q-b)*split(b,2) for b in (2,min(q,j)))
    return min((q-b)*((d-1)*split(1,1)+split(b-d+1,1))
               for b in (d,min(q,j+d)))

@cache
def edge_cap(i):
    if i < 2: return 0
    return max(edge_cap(j)+edge_cap(i-j)+j for j in range(1,i//2+1))

@cache
def correction(m,n,prefix,caps=()):
    L = m-n-2
    q = m//2-1
    inf = 10**40
    @cache
    def bounds(s):
        if not caps: return [edge_cap(i) for i in range(L+1)]
        best = [0]+[-inf]*L
        for cap in caps:
            # caps list only nonempty original cells, hence at least one
            # projected pattern remains inside each of them.
            new = [-inf]*(L+1)
            for j in range(1,min(1<<s,cap)+1):
                v = edge_cap(j)
                for k in range(j,L+1):
                    new[k] = max(new[k],best[k-j]+v)
            best = new
        return best

    @cache
    def best(s,j):
        v = [inf]*(L+1)
        if s == 0: return v
        h = n-prefix-s
        high = min((L-j)//2, L-q, bounds(s)[L-j]//s)
        low = max(2 if j < 2 else 1, (3*(h+1)+1)//2-j)
        # During the first two reverse deletions no original set of
        # size >= 3 can be supported solely on the deleted bits.
        q0 = q+C if h < 2 else q
        for d in range(high,low-1,-1):
            nxt = 0 if j+d >= q else best(s-1,j+d)[(d+1)//2]
            v[d] = min(v[d+1],charge(q0,j,d)+nxt)
        v[:low] = [v[low]]*low
        return v
    ans = best(n-prefix,0)[2]
    best.cache_clear()
    bounds.cache_clear()
    return min(ans,10**20)*R//DEN

def patterns(t):
    # Masks in binary order. The three singleton counts can be sorted.
    x = [0]*8
    def visit(i,budget):
        if i == 7:
            for v in range(max(14,x[3],x[5],x[6]),budget+1):
                x[7] = v
                yield tuple(x)
            return
        lo = max([5]+[x[i^(1<<j)] for j in range(3) if i>>j & 1])
        if i in (2,4): lo = max(lo,x[i//2])
        for v in range(lo,min(budget-14-5*(6-i),t//(1<<(3-i.bit_count())))+1):
            x[i] = v
            yield from visit(i+1,budget-v)
    yield from visit(0,t)

def unions(h,x):
    # Exterior-only cell h, followed by the eight center-present cells.
    b = [h+v for v in x]
    for k in (1,2,4):
        for i in range(8):
            if i & k: b[i] += b[i^k] - h
    b = [v*v-h*h for v in b]
    for k in (1,2,4):
        for i in range(8):
            if i & k: b[i] -= b[i^k]
    return b

def witnesses(t,n,x):
    # r edges at the center, j containing z, degree t-delta at z.
    for r in range(5,x[0]+1):
        for j in range(2,(r-1)//2+1):
            z = [0]*8
            def visit(i):
                if i == 8:
                    for delta in range((r-1)//2-j+1):
                        a1 = t-delta-sum(z)
                        if 1 <= a1 < 2*t+1-sum(x):
                            yield a1,tuple(z)
                    return
                ds = [i^(1<<k) for k in range(3) if i>>k & 1]
                lo = max([j]+[z[d] for d in ds])
                hi = x[i]-max([r-j]+[x[d]-z[d] for d in ds])
                if i == 7: lo = max(lo,n-4)
                for v in range(lo,hi+1):
                    z[i] = v
                    yield from visit(i+1)
            yield from visit(0)

def refined(m,n,x):
    a = m-sum(x)
    q = m//2-1+C
    h = a+C-2
    f = list(x)
    for i in (3,5,6): f[i] -= 1
    f[7] -= n-3
    w = unions(h,f)
    base = correction(m,n,5)
    for a1,z in witnesses(m//2,n,x):
        b = a1-1
        g = list(z)
        for i in (3,5,6): g[i] -= 1
        g[7] -= n-4
        e = [u-v for u,v in zip(f,g)]
        assert min(e+g) >= 0
        w0 = unions(h-b,e)
        out = xh((h-b)**2)+xh(h*h-(h-b)**2)-block_lower(a)
        out += sum(w0[i]*logpair(x[i]-z[i])[1]+(w[i]-w0[i])*logpair(z[i])[1]
                   for i in range(8))
        inp = xl(h-b)+xl(b)+sum(map(xl,e+g))-xh(C)
        score = out-P*q*inp//DEN-base
        if score >= 0:
            caps = tuple(sorted(v for v in [h-b-C,b]+e+g if v))
            assert sum(caps) == m-n-2
            score += base-correction(m,n,5,caps)
        yield score

def run(m):
    t = m//2
    q = t-1+C
    log = [0]+[logpair(i)[1] for i in range(1,m+1)]
    ent = [xl(i) for i in range(m+1)]
    # The only n-dependent star term is the last cell, together with
    # the suffix correction. For n >= 20 drop the entire correction.
    tail = {}
    for u in range(14,t-35+1):
        v = []
        for n in range(15,u+2):
            d = correction(m,n,4) if n < 20 else 0
            v.append(((m-n-2+C)**2*log[u]-P*q*ent[u-n+3]//DEN-d,n))
        tail[u] = sorted(v,reverse=True)
    ah = {a:xh((a+C-2)**2)-block_lower(a) for a in range(t+1,m-48)}
    worst = -10**40
    count = left = trials = 0
    for x in patterns(t):
        count += 1
        a = m-sum(x)
        h = a+C-2
        f = list(x)
        for i in (3,5,6): f[i] -= 1
        f[7] = 0
        w = unions(h,f)
        score = ah[a]+sum(w[i]*(log[x[i]]-log[x[7]]) for i in range(7))-h*h*log[x[7]]
        score -= P*q*(ent[h]+sum(ent[i] for i in f)-xh(C))//DEN
        for price,n in tail[x[7]]:
            if score+price < 0:
                worst = max(worst,score+price)
                break
            left += 1
            for margin in refined(m,n,x):
                trials += 1
                if margin >= 0:
                    raise RuntimeError((m,n,x,margin/S))
                worst = max(worst,margin)
    print(m,count,left,trials,(-worst)//S,flush=True)

if __name__ == '__main__':
    print('m patterns refinements witness_tests minimum_margin_floor')
    for m in (list(map(int,sys.argv[1:])) or range(151,160,2)):
        assert m in range(151,160,2)
        run(m)
