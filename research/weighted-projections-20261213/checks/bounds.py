"""Rational verification. Use python3 -IB bounds.py. All logs are natural."""
from fractions import Fraction as F
from functools import lru_cache
if not __debug__: raise RuntimeError("Do not disable assertions")
C,A,D,eps,a=map(F,('1.29','1.79','1.8456','.0000001','.4017775'))
b=a*C/(C-eps)
v=1-b
c=C/(b*A)
assert b==F(20731719,51599996)
assert 2*b<1 and D+eps<2*C
assert F('.0004')<F(41243913,10**11)
sharp=b*(A+F('.016')*F('1.85'))/C
print('Base',b, float(b))
print('Separation coefficient',sharp,float(sharp))

def shape(beta,r,y):  # y is an upper bound on tau/L
    z=(D+eps)*beta/C
    E=b*b*v*y
    assert b+E<F(1,2) and 0<=r<a and C/(2*(C-eps)) < 1-r
    if r:
        for w in (0,r):
            assert b-w-z*(1-w)*(b+E-w)>0
    assert z*(1-r)+b*y*(A+C*(v-r))/C<1
    return E

u,beta,r=F('.44'),F('.52'),F('.32')
assert beta*v/u<1
shape(beta,r,u/v)
assert u/v+u*u/(beta*v*v)<c
print('Closed formula passed.')

@lru_cache(None)
def logbounds(x):
    if x>2:
        a0,a1=logbounds(x/2)
        b0,b1=logbounds(F(2))
        return a0+b0,a1+b1
    assert 1<=x<=2
    w=(x-1)/(x+1)
    s=2*sum(w**j/j for j in range(1,46,2))
    return s,s+2*w**47/(47*(1-w*w))
def upperexp(x):
    assert 0<=x<20
    z=s=F(1)
    for j in range(1,61):
        z*=x/j
        s+=z
    return s+z*x/(61-x)

for m,beta0,r0,t0 in [
 (100,'.620','.32','2.425'),
 (151,'.622','.32','2.565'),
 (1000,'.630','.33','3.112'),
 (10**4,'.638','.34','3.626'),
 (10**6,'.649','.35','4.357'),
 (10**12,'.666','.37','5.585'),
 (10**30,'.681','.38','7.163'),
 (10**100,'.692','.39','9.199')]:
    beta,r,t=map(F,(beta0,r0,t0))
    lo,hi=logbounds(F(m))
    E=shape(beta,r,t/lo)
    # For fixed t the coefficient (cL-t)/(beta L) and the second
    # exponential remainder increase with L. Use lower log endpoint.
    k=beta*lo
    assert c*lo>t
    # Dropping the positive exponential is safe whenever k*v > 1.
    den=max(F(0),k*v-1)
    if k*v<20: den=k*v-1+1/upperexp(k*v)
    assert upperexp(t*v)-1-t*v < (c*lo-t)*den/k
    p=b+b*b*v*t/hi
    print(f'{m}: {beta0}, {r0}, {t0}, 0.{int(10**8*p):08d}, ceil(m*p) >= {1+int(m*p)}')
