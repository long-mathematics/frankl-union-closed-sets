"""Reproduce numerical enclosures for the restriction proof. Python 3.10+."""
from fractions import Fraction as Q
from math import isqrt
if not __debug__:
    raise RuntimeError("Enable assertions.")

def ln_one_two(x):
    assert 1 <= x <= 2
    u = (x-1)/(x+1)
    lo = 2 * sum(u**i/i for i in range(1, 31, 2))
    return lo, lo + 2*u**31/(31*(1-u*u))

a,b = ln_one_two(Q(2))
assert Q(".6931") < a < b < Q(".6932")

def logbounds(x):
    assert x > 0
    k=0
    while x < 1:
        x *= 2
        k -= 1
    while x >= 2:
        x /= 2
        k += 1
    l,h = ln_one_two(x)
    return k+l/b, k+h/a

def lo(x):
    return logbounds(x)[0]
def hi(x):
    return logbounds(x)[1]

def sqrtbounds(x):
    d=10**15
    k=isqrt(x.numerator*d*d//x.denominator)
    return Q(k,d), Q(k+1,d)

def entropy(x):
    return x*lo(1/x)+(1-x)*lo(1/(1-x)), x*hi(1/x)+(1-x)*hi(1/(1-x))

assert hi(Q(6,5)) < Q(".27")
assert Q("1.5") < lo(Q(3)) < hi(Q(3)) < Q("1.6")
assert Q(".27")/Q(".53")*Q("2.53")/Q("1.73") < 1
assert Q("1.6")*Q(".27")/Q(".73")*Q("3.23")/Q("2.23") < 1
print("Comparable pair bounds passed")

# A bound of the form A0+A1 V+A2 sqrt(V) < b0+b1 V.
def quad(A0,A1,A2,b0,b1):
    assert A0 < b0 and A1 < b1 and A2*A2 < 4*(b0-A0)*(b1-A1)

# Four incidences
assert 4*a/3 > Q(".92")
d=Q(7,6)-Q(17,16)
assert Q(11,16)-d/4 < Q(2,3) and Q(5,12)+d < Q(".92")
d=Q(7,6)-Q(59,64)
assert Q(11,16)-d*3/16 < Q(".6417")
assert Q(5,12)+d*3/4 < Q(".601")
assert d/2*sqrtbounds(Q(3,4))[1] < Q(".1061")
quad(Q(".6417"),Q(".601"),Q(".1061"),Q(2,3),Q(".92"))

# Three incidences
assert hi(Q(".6816")) < -Q(".553") and Q(".6816")*2*a > Q(".944")
d=Q(7,6)-Q(31,32)
assert Q(13,18)-d*2/9 < Q(".67825")
assert Q(5,12)+d <= Q(".6146")
assert d/3*sqrtbounds(Q(2,3))[1] < Q(".0539")
quad(Q(".67825"),Q(".6146"),Q(".0539"),Q(".6816"),Q(".944"))
d=Q(17,16)-Q(3,4)
assert Q(17,32)+Q(15,32)/3-d/9 < Q(".65278")
assert Q(15,32)+d/2 <= Q(".625")
assert d/3*sqrtbounds(Q(2,3))[1] < Q(".0851")
quad(Q(".65278"),Q(".625"),Q(".0851"),Q(".6816"),Q(".944"))
print("Quadratics for three and four incidences passed")

for t in (Q(0),Q(1,4)):
    r=Q(3,4)*t
    s=Q(1,2)+Q(3,16)*(1-t)
    assert 1-s+(s-r)/(4*b) > Q(".522")
assert 1-1/(4*Q(".522")) > Q(".52")
r,s,x=Q(3,8), Q(19,32), Q(3,5)
v=x*r+(1-x)*s
ul,uh=sqrtbounds(x*(1-x))
L=1-2*uh+entropy(x)[0]-v*entropy(x*r/v)[1]
Dlo=(2*x-1)/uh+lo((1-x)/x)-r*hi(v/(x*r))+s*lo(v/((1-x)*s))
Dhi=(2*x-1)/ul+hi((1-x)/x)-r*lo(v/(x*r))+s*hi(v/((1-x)*s))
assert L > Q(".528") and 0 < Dlo < Dhi < Q(".005")
print("Two incidences and convex tangent passed")

assert hi(Q(3,2)) < Q(".585") and hi(Q(10,7)) < Q(".520")
assert hi(Q(100,67)) < Q(".578")
assert 1/(1-Q(".585")) < Q("2.41")
for d,C,w,intercept,mag in [
    (2,Q(2),Q(".01"),Q(".4"),Q("5.05")),
    (3,Q("2.17"),Q(".0001"),Q(".1925"),Q("10.49"))]:
    v=Q("2.41")
    assert v-(v-1)/(1+(d-1)*v) < C
    p0=Q(1,2**d)
    assert lo((1-w)/(1-p0)) > intercept
    assert lo(w*(1-p0)/((1-w)*p0)) > -mag
    alpha=Q(".520") if d==2 else Q(".553")
    for endpoint,c,delta in [
        (Q(".67"),Q(".361"),Q(".585")),
        (Q(".70"),Q(".29"),Q(".578"))]:
        assert c*hi(1/(1-endpoint)) < lo(1/endpoint)
        assert C*(delta-alpha) <= c*intercept
        assert C*2**d*Q(".30")/b > c*mag
print("Discarded-selection entropy bounds passed")
