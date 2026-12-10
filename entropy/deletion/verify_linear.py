"""Rational checks for the conditional linear bounds. Python 3.10+."""
from fractions import Fraction as F

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

D = F(236068, 10**6)
G = F(305, 1000)
assert (2+D)**2 > 5 and D < G

# Minimum total edges, minimum residual edges, asserted threshold.
CASES = [
    (5, 2, F(12295,1000)),
    (5, 0, F(11850,1000)),
    (4, 0, F(10283,1000)),
    (3, 0, F(8377,1000)),
    (2, 0, F(6981,1000)),
]
COST = [F(0), F(1), F(3,2), F(2), F(7,3)]


def mean_loss(B, a, b):
    """Integral of V_B against the uniform law on [a,b]."""
    assert B > 0 and 0 <= a < b <= 1
    z = 1-2*B/G
    def primitive(p):
        u = max(0,p-z)
        return u**4/4 + z*u**3/3
    return B*(1-D/G)*(a+b) + (D*G/(2*B))*(primitive(b)-primitive(a))/(b-a)


def pass_box(c0,c1,h0,h1,f,rate):
    # Necessary conditions imply L > 4y and L <= c1 - s1.
    # Restrict attention to b>=0, so y+b=1+f-min(rate*h,1).
    y0 = 1+h0/2
    s0 = 1+f-min(rate*h0,1)
    s1 = 1+f-min(rate*h1,1)
    b0 = s0-y0
    L0 = max(4*y0, c0-s0)
    L1 = c1-s1
    if L0 >= L1 or b0 <= 0:
        return True
    # Upper bounds for B and both integration endpoints.
    # Each of the two endpoints of the true interval may be
    # increased, by monotonicity of V_B, using common quantiles.
    B = b0/L0
    lo = F(1,2)-s1/(2*L1)
    hi = F(1,2)+(b0-y0)/(2*(L0 if b0>=y0 else L1))
    return s1/L1 > D + mean_loss(B,lo,hi)


def verify(r,s,ceiling):
    k = r-1
    f = COST[k]
    hmax = F(k-s)
    rate = max((f-COST[k-j])/j for j in range(1,k-s+1))
    # b decreases in h. When its proposed lower bound reaches 0,
    # the estimate c >= y*(1+1/D) alone suffices.
    stop = max(f/(rate+F(1,2)), 2*(f-1))
    assert f-min(rate*stop,1)-stop/2 == 0
    if stop <= hmax:
        assert (1+stop/2)*(1+1/D) > ceiling
    # At h below the cutoff and for c<=ceiling, every feasible
    # point lies in the initial rectangle. All tests are strict.
    stack=[(F(5),ceiling,F(0),min(hmax,stop))]
    leaves=0
    while stack:
        c0,c1,h0,h1=stack.pop()
        if pass_box(c0,c1,h0,h1,f,rate):
            leaves+=1
            continue
        assert c1-c0+h1-h0>F(1,10**12)
        if c1-c0>2*(h1-h0):
            m=(c0+c1)/2
            stack.extend([(c0,m,h0,h1),(m,c1,h0,h1)])
        else:
            m=(h0+h1)/2
            stack.extend([(c0,c1,h0,m),(c0,c1,m,h1)])
    print("PASS r >=",r,"s >=",s,"through",ceiling,"rate",rate,"boxes",leaves)


if __name__ == "__main__":
    for case in CASES:
        verify(*case)
