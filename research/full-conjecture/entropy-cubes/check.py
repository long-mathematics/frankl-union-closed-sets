"""Rational checks for the cube lemma and the transfer constants. No external replay."""
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError('Enable assertions')
eps = F(1,10**35)


def series(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    value = 2*sum(z**k/k for k in range(1,81,2))
    assert 2*z**81/(81*(1-z*z)) < eps
    return value


def loglow(x):
    assert 0 < x <= 1
    k = 0
    while x < 1:
        x *= 2
        k += 1
    return series(x)-k*(series(F(2))+eps)


def h(x):
    # loglow errors are nonpositive. Round outward before further computations.
    assert min(x,1-x) >= F(1,1000000)
    scale = 10**20
    u = (-(x*loglow(x)+(1-x)*loglow(1-x)))*scale
    top = F(u//1+1, scale)
    return top-2*F(1,scale), top


phi = F('1.61803398')
assert phi*phi < phi+1
# p, rate q, lower bound for addition probability, dimension coefficient
for row in ['.38880 .886 .098 .076', '.390 .898 .085 .063',
            '.400 .951 .0355 .0195', '.410 .975 .0167 .007',
            '.420 .9876 .0078 .00247', '.430 .9945 .00333 .0008',
            '.440 .9979 .00122 .00021', '.450 .9994 .000339 .00004']:
    p,q,a,c = map(F,row.split())
    s = 1-p
    assert s*h(q)[0] > q*(a+p)*h(a/(a+p))[1]
    gain = s*h(q*q)[0]/(q*h(q)[1])-1
    loss = 1-phi*s
    assert gain>0 and loss>0 and a*gain>c*h(p)[1]*(gain+loss)
    print('Cube dimension coefficient', row)
# Logarithmic comparisons in conditional transfer
s = F('.6112')
q = F('.82087')
assert h(1-s)[1] < F('.669')
assert s*h(q)[0] > F('.350')*q
assert s*h(q*q)[0] > F('1.000168')*q*h(q)[1]
assert 1-phi*s < F('.011061')
gamma = 2*s-1
T = F('9.55')
B = T+(1-(1-F('.12875'))*(1+gamma))/gamma
K = F('12.382')
assert 0 < B and B+T*gamma+1 < K
A = F('.0000364') / F('.669')
g,b = F('.000168'), F('.011061')
t = g*A/(K*(g+b)+A)
assert t>F('.0000000657')
assert (1-s)*(1+t)>F('.388800025')
assert 1+1/(1-2*F('.388800025'))>F('5.4964038')
print('Transfer scalar checks passed under the stated local inputs')
