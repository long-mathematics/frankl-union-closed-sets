"""Exact continuation of ../check_height_triple.py for 131 <= u <= 154."""
from collections import Counter
from fractions import Fraction as F
from math import ceil, comb
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_height_triple as previous


def small(u):
    count = 0
    for r in range(17, previous.R):
        z = (r-1)//14
        lost = z*(1+comb(r, 2))
        for N in range(u, sum(comb(r, j) for j in range(4))+1):
            # All four terms below bound 1008 times I, within their branches.
            no_exception = 168*(N-15)*r
            singleton = 56*(2*N-32)*r + (22*r-30)*r*52
            projection = 21*(2*N-54+22*(N-lost))*r
            incidence = 1008*r*(24*N-54+22*(r-z)*u)//(48+22*r)
            I0 = max(1008*r*u, min(no_exception, max(singleton, projection, incidence)))
            J0 = (I0+1007)//1008-r
            M = N-r-1
            h = J0//M
            assert h >= 2
            residual = 2*comb(r,3)-(h-1)*(2*J0-(h+2)*M)
            if residual >= 0:
                assert r > 2*h+2
                H = min(F(9), F(residual,r*(r-2*h-2)))
                I = max(r*u, min(r*(N+12-3*H)/6, max(
                    r*(2*N+40-8*H+(22-F(30,r))*13*r/14)/18,
                    r*(2*N+18-8*H+22*(N-lost))/48,
                    r*(24*N+18-8*H+22*(r-z)*u)/(48+22*r))))
                J = ceil(I)-r
                h = J//M
                assert h >= 2 and (h-1)*(2*J-(h+2)*M)>2*comb(r,3), (u,r,N)
            count += 1
    return count


def designs(u, r, N, k, L):
    """Return rejection labels. Check rank and pair bounds independently."""
    assert 10 <= L <= r//2
    bmax = r-L+1
    assert bmax < u
    H = N-bmax-(r-L-k+1)-L*(u-bmax)
    if H < 0:
        return 'surplus'
    bmin = bmax-H//(L-1)
    d = max(0, 2*(bmin-1)-(r-L))
    T = N-bmin-r+k-1
    P = u-bmin+H-2
    assert d > 0 and P > 0 and T > 0
    # E is a lower bound on the number of nonzero entries.
    E = d*max(0, u-H-2)-T
    lmax = L+H//(L-1)
    lo, hi = 0, r*H+1
    while hi-lo > 1:
        v = (lo+hi)//2
        if v <= H*lmax or v*(v-H)*(v-H*lmax) <= H*H*6*comb(r,3):
            lo = v
        else:
            hi = v
    E = max(E, d*(u-2)-T-lo)
    assert E > T, (u,r,N,k,L,T,P,E)
    amax = T-ceil(F(E,P))
    if amax < 0:
        return 'capacity'
    rank = False
    for h in range(2, P+1):
        if (h-1)*T >= E:
            break
        n = ceil(F(E-(h-1)*T, P-h+1))
        if n*h*h > amax*(h*h+n-1):
            rank = True
            break
    cap = 4*E > (P+1)*T
    p0 = u-bmin-1
    assert p0 >= 2
    pairs = (4*E-T)**2 > T*((2*p0-3)*T+2*(P+1)*H)
    assert rank or pairs, (u,r,N,k,L,T,P,E)
    if rank and pairs:
        return 'both_capacity' if cap else 'both'
    return 'rank' if rank else ('pairs_capacity' if cap else 'pairs')


def refine(u, r, N):
    k = max(0, min(13, (N-r+77)//(u-1))) if r >= u else 0
    M = N-r+k-1
    assert M > 0
    # One feedback step using the integer secant residual.
    H = 9
    for step in range(2):
        B = max(u, min(F(N+12-3*H, 6),
                       F(2*N+40-8*H, 18)+(22-F(30,r))*(13*F(r,14)-k)/18))
        J = r*(B-1)
        h = J//M
        if h < 2:
            break
        residual = 2*comb(r,3)-(h-1)*(2*J-(h+2)*M)
        if residual < 0:
            return 'feedback' if step else 'secant'
        if r <= 2*h+2:
            break
        H = min(H, F(residual, r*(r-2*h-2)))
    a = (B-1)/M
    assert a > F(1,r)
    coeff = F((r-1)*(r-2), r*r)
    z = a-coeff/(B-1)/(a-F(1,r))
    for _ in range(5):
        if z > F(1,r):
            z = max(z, (B-1-coeff/(3*(z-F(1,r))**2))/M)
    L = ceil(z*r)
    if L > r//2:
        return 'half'
    return designs(u, r, N, k, L)


def cover(u):
    # Verify the range assumptions for the inherited estimates.
    assert 1+comb(16,2) < u and 14*u-comb(14,2) > 13*u
    assert F(1,2)*(F(1,2)-F(1,18)) >= F(2,9)
    assert F(9*8,17**2) >= F(2,9)
    assert u+8*(u-9)>sum(comb(17,j) for j in range(4))
    assert 26*(1-F(23,44)-F(1,u)) > 12
    assert all((2-F(18,h))*(u+(h-1)*(u-h)) > 26*h-36 for h in range(10,52))
    assert previous.R == 43 and u >= 122
    short = small(u)
    todo = [(F(0), F(23*u-30,22*u), F(1), F(13), 0)]
    seen = {}
    old = 0
    while todo:
        x, y, c, d, depth = todo.pop()
        if previous.rule(x, y, c, d, u, True):
            old += 1
            continue
        r, N = ceil(x*u), ceil(c*u)
        if y*u < r+1 and d*u < N+1:
            assert r >= previous.R and r <= y*u and N <= d*u
            if (r,N) not in seen:
                R, C = F(r,u), F(N,u)
                seen[r,N] = ('exact' if previous.rule(R,R,C,C,u,True)
                             else refine(u,r,N))
            continue
        assert depth < 32
        if depth % 2 == 0:
            mid = (x+y)/2
            todo.extend([(x,mid,c,d,depth+1), (mid,y,c,d,depth+1)])
        else:
            mid = (c+d)/2
            todo.extend([(x,y,c,mid,depth+1), (x,y,mid,d,depth+1)])
    counts = Counter(seen.values())
    print(u, short, old, len(seen), *(counts[key] for key in LABELS))
    return counts


LABELS = ('exact','secant','feedback','half','surplus','capacity','rank','both','both_capacity','pairs_capacity','pairs')
if __name__ == '__main__':
    previous.trace_costs()
    print('u small inherited refined', *LABELS)
    total = Counter()
    for u in range(154,130,-1):
        total.update(cover(u))
    print('Totals for refined points', *(total[key] for key in LABELS))
    print('Bounds on u m n', 130, 72*130-71, (23*130-30)//22+3)
