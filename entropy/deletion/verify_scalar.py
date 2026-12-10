"""Two scalar entropy majorants. Only rational arithmetic is needed."""
from fractions import Fraction as F
from functools import lru_cache
if not __debug__:
    raise SystemExit("Run with assertions enabled.")
def log_small(x):
    # 1 <= x <= 2, tail after denominator 31 bounded geometrically.
    assert 1<=x<=2
    z=(x-1)/(x+1)
    v=2*sum(z**j/j for j in range(1,32,2))
    return v,v+2*z**33/(33*(1-z*z))
lo2,hi2=log_small(F(2))
@lru_cache(None)
def neglog(x):
    assert 0<x<=1
    n=0
    while x<1:
        n+=1
        x*=2
    low,high=log_small(x)
    return n*lo2-high,n*hi2-low
def entropy(x,k):
    return x*neglog(x)[k]+(1-x)*neglog(1-x)[k]
def check(N):
    assert N%1000==0
    for i in range(7*N//10,999*N//1000):
        r=F(2*i+1,2*N)
        slope_lo=neglog(r)[0]-neglog(1-r)[1]
        slope_hi=neglog(r)[1]-neglog(1-r)[0]
        for x in (F(i,N),F(i+1,N)):
            slope=slope_hi if x>r else slope_lo
            # Concavity of h(x^2) and of (a*x-b)*h(x) on this interval.
            for a,b in ((F(173,100),F(79,1000)),(F(2),F(305,1000))):
                # Endpoint of the tangent drawn at r. Coefficient at x is positive.
                upper=(a*x-b)*entropy(r,1)+(a*r-b)*(x-r)*slope
                assert entropy(x*x,0)>upper, (i,x,a,b,N)
    print('PASS both scalar bounds on',299*N//1000,'subintervals')
if __name__=='__main__':
    assert neglog(F(1,1000))[0]>6 and hi2<F(7,10)
    check(1000)
