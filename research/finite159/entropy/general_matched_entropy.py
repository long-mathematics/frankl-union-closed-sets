"""Certified entropy correction using multiplicities in successive projections.

All arithmetic in the checker is integer. Natural logarithms are used. For
a normalized minimum family put L=m-n-2, k=(m-1)//2-n, q=L-k. Let R be the
ordinary L rows, E the number of edges from R to the marked rows, and c>=0
the (optional) additional input mass assigned to the empty set. For N=L+c,
Z the union of two independent draws, phi=(1+sqrt(5))/2 and a reserved prefix
P of any r coordinates the bound is

 N^2 H(Z) >= phi*(q+c)*(N log N - c log c) + 4.48 sum_i (k-d_i)
              + prefix_gain + correction(n,m,r,price) - price*E.

Here prefix_gain is N^2 H(Z_P) less phi*(q+c)*N H(X_P) and less the 4.48
charge on the r reserved coordinates. The gain is 0 for r=0. Equivalently
charge phi and the degree correction only on the nonreserved coordinates.
One may replace phi by any smaller positive number throughout. In the
antichain case E=2*F[n-2]. Slightly more generally the price need only be
paid on sum_i max(0,4-e_i), where e_i counts internal ordinary edges in a
free direction. The proof needs e_i>=2 in all directions. No solver needed.
"""
from functools import lru_cache
import argparse

cache = lru_cache(maxsize=None)
S = 10**14
assert 9*S < 4*3**41
G = 3819660  # G/10**7 < 2-phi
assert (3*10**7-2*G)**2 > 5*10**14


@cache
def _series(x, y):
    # Outward interval for S*2 atanh(x/y), 0<=x/y<=1/3.
    assert 0 <= 3*x <= y and y > 0
    p, q, a = x, y, 0
    for i in range(20):
        a += (2*S*p)//((2*i+1)*q)
        p *= x*x
        q *= y*y
    # Lower sum loses <20 units. Tail <= (9/4) 3^-41 < 1/S.
    return a, a+21


@cache
def _log(z):
    assert isinstance(z, int) and z>0
    h = z.bit_length()-1
    b = 1<<h
    l,u = _series(z-b,z+b)
    x,y = _series(1,3)
    return l+h*x, u+h*y


@cache
def _split(u,v):
    return (u+v)*_log(u+v)[0] - u*_log(u)[1] - v*_log(v)[1]


@cache
def _cube(t):
    if t<2:
        return 0
    return max(_cube(u)+_cube(t-u)+u for u in range(1,t//2+1))


@cache
def _limit(t,s):
    # For s free directions and t vertices, elementary total-edge bound
    # followed by sum_i (2*d_i-1)/(1+log_2 d_i) <= t-1.
    assert t>0 and s>0
    a=0
    b=min(t//2,_cube(t)//s)+1
    while a+1<b:
        d=(a+b)//2
        if (1<<((2*d-1)*s)) <= (2*d)**(t-1):
            a=d
        else:
            b=d
    return a


@cache
def general_correction(n,L,k,edge_floor=2,reserve=0,price=25,priced_floor=None, bonus=0, distance=3, carry=False):
    """Return D in whole units, less price times sum_i(priced_floor-e_i)_+."""
    if priced_floor is None:
        priced_floor=edge_floor+2
    assert all(type(i) is int for i in (n,L,k,edge_floor,reserve,price,priced_floor))
    assert n>=1 and 0<=reserve<=n and price>=0 and 2<=edge_floor<=priced_floor
    q=L-k
    assert edge_floor<=k<=q
    lower=[0]*(n+1)
    for h0 in range(1,n+1):
        while (2*edge_floor)**lower[h0] < 1<<((2*edge_floor-1)*h0):
            lower[h0]+=1
    den=10**7*S
    inf=10**60
    e11,e21=_split(1,1),_split(2,1)
    h=[_split(i+1,1) for i in range(L+1)]

    @cache
    def step0(j,d,x,extra):
        Q=q+extra
        # x is the number of splits in the immediately preceding deletion.
        # At least x cells are nonsingletons and the current direction had
        # at least x edges in the preceding projection. Both facts are used.
        a=max(edge_floor,d,x)
        value=inf
        for r in range(a,max(a,priced_floor)+1):
            if 2*r>j+2*d:
                break
            B=min(Q,j+2*d-r)
            # For a single split the exact entropy at the reduced present mass is available.
            z=(Q-r)*r*e11
            if d==1:
                z=min(z,(Q-B)*_split(B,r))
            elif B>r:
                for b in (B,min(B,j+r+1-x)):
                    w=max(0,b-r+x-j-1)
                    assert 0<=w<d and 0<=b-r-w<=L
                    z=min(z,(Q-b)*((r-w-1)*e11+w*e21+h[b-r-w]))
            value=min(value,G*z+max(0,priced_floor-r)*price*den)
        return value

    @cache
    def step(j,d,x,extra):
        old=step0(j,d,x,extra)
        # Charge the additional empty weight even after it can share a
        # splitting history. Proof in ../finite161/README.md, Section 3.
        if carry and d>=2:
            return max(old,step0(j+bonus,d,x,bonus))
        return old

    @cache
    def best(s,j,x):
        if j>=q or s==reserve:
            return 0
        if L-j>1<<s:
            return inf
        low=max(1,(x+1)//2,(2*edge_floor-j+1)//2,lower[n-s+1]-j,L-j-(1<<(s-1)))
        high=min(k,_limit(L-j,s-reserve))
        return min((step(j,d,x,bonus if n-s+1<distance else 0)+best(s-1,j+d,d) for d in range(low,high+1)),default=inf)

    answer=best(n,0,0)
    assert 0<=answer<inf
    best.cache_clear()
    step.cache_clear()
    return answer//den


@cache
def correction(n,m,reserve=0,price=25):
    assert type(m) is int and m%2==1
    return general_correction(n,m-n-2,(m-1)//2-n,2,reserve,price)


if __name__=='__main__':
    for n in range(16,23):
        print(n,[general_correction(n,153-n-2,75-n,e,price=0) for e in [2,4]])
