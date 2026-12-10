"""Exact lower bounds for regular linear generating families."""
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError('Run without -O')

rows=[(13,2020,5780),(14,1280,7490),(15,870,8117),(16,610,8360),
      (17,437,8487),(18,317,8564),(20,170,8650)]
for k,i,j in rows:
    x=F(i,10**5)
    rho=F(3,4)
    p=rho**k/2
    assert p<=x*(1-x)**(2*k)
    L=2*(k-1)*p/(1-x)**(4*k-2)
    R=3*p/(1-x)**(2*k-2)
    W=max(1-L,F(3,4)-L/2)-R
    assert W>0
    lower=1-F(1,8)/W
    assert lower>F(j,10000)
    assert rho/(1-x)**2<1 and rho*k/((k-1)*(1-x)**4)<1
    print('k >=',k,'frequency >',lower.numerator*10**8//lower.denominator,'/ 100000000')
