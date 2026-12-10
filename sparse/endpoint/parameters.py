"""Rational brackets for the Liu–Jiang limiting parameters."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Run without -O")

def ln(x):
    """Enclose log x for x in [3/10,2]."""
    assert Q(3,10) <= x <= 2
    u = (x-1)/(x+1)
    p = sum(2*u**j/j for j in range(1,100,2))
    rem = 2*abs(u)**101/(101*(1-u*u))
    return p-rem, p+rem

def f(x,k):
    return (1-x)*ln(1-x)[k]+x*ln(1+x)[k]

a=Q('0.690907738725407754557261')
b=a+Q(1,10**24)
assert f(a,1)<0<f(b,0)
A=Q(1,2)+(1-b)*ln(1+a)[0]/(2*ln(Q(2))[1])
B=Q(1,2)+(1-a)*ln(1+b)[1]/(2*ln(Q(2))[0])

def check(lo,hi,S):
    assert Q(S)<lo<=hi<Q(S)+Q(1,10**18)
check(A,B,'0.617114740033202203')
check(1-B,1-A,'0.382885259966797796')
check(1/(2*B),1/(2*A),'0.810222099010467390')
check(1+1/(2*B-1),1+1/(2*A-1),'5.269317422027741805')
print('Verified x*, mu, C*, w0, and linear coefficient.')

den = 100_000_000_000
assert Q(61711474003,den) < A < B < Q(61711474004,den)
assert 1/(2*B) > Q('0.81')
assert Q('1.61803')**2 - Q('1.61803') < 1
assert ln(Q(2))[0] > Q('0.693')
assert ln(Q(3,2))[1] + ln(Q(2))[1] < Q('1.099')
assert (1/A-Q('1.61803'))*Q('1.099')**2/(4*Q('0.693')) < Q('0.0011')
print('Verified directed bounds and the fourth-coordinate allowance for Slim.cpp.')

# Joint use of the endpoint and the rank test in frequency/README.md.
L, H = ln(Q(5, 4))
L += ln(Q(2))[0]
H += ln(Q(2))[1]
c = Q('0.38288')
assert 1-B > c
assert 14*ln(Q(2))[0] + ln(Q(30000, 2**14))[0] > 10
assert 1-A + Q('0.251')/20 < Q('0.4001')
assert Q(3,2)-2*(1-c*Q('0.5999'))*H > 0
for t in [Q('0.5999'), Q('0.61712')]:
    coeff = 1-(1+2*c-c*c)*t*t
    assert coeff > 0
    assert coeff*L + Q(3,2)*(1+c)*t-Q(11,8) > Q('0.251')
print('Verified the two-coordinate rank estimates.')
