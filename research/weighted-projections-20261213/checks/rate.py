"""Verify the rational bounds used for the all-orders rate comparison.
No external dependencies. The analytic proof is in Section 6.
"""
from fractions import Fraction as F
from math import factorial
if not __debug__: raise RuntimeError("Do not disable assertions")

def exp_lower(x):
    return sum(x**i/factorial(i) for i in range(17))

r=F(65,100)
assert all(s*s*r**(s-1)<5 for s in range(2,6))
assert F(6,5)**2*r < 1
assert F(3,2)*r < 1
assert r*(1+r*r/(1+r))<1
assert 2*r*r<1
assert exp_lower(F(1))>F(1000,368)
assert exp_lower(F(7,10))>2 and exp_lower(F(1,2))>F(162,100)
assert exp_lower(F(4,5))>F(100,45)
assert exp_lower(F(1))>F(65,35)
assert F(8,10)*5+1<6
assert 2*F(368,1000)+3*F(7,10)<3
assert F(2236,1000)**2<5<F(22361,10000)**2
dmin=F(3819,10000)
assert dmin<(3-F(22361,10000))/2
assert dmin-F(35,100)>F(1,40)
assert exp_lower(F(97,100))>1/dmin and dmin/F(97,100)>F(39,100)
assert F(39,100)*(F(472,1000)-F(368,1000))>F(4,100)
print("Rate constants and the bounds uniform over s >= 2 passed.")

# Constants in the review appendix. The supporting-line proof is analytic.
r=F(619,1000)
assert (1-dmin)/dmin<F('1.62')
assert 1+r/2+r*r/3-1/(1-r)+2/(1+r)>F('.04')
assert 2-r-5*r**3>0
assert 2*F('.65')*2*F('.8')<3
assert 2*(2*r-1)/(1-(2*r-1)**2)<F('.51')
assert exp_lower(F('.5'))>r/(1-r)
assert 1-2*r*F('.5')>0
print("Strengthened rate constants passed.")
