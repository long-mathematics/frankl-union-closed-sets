"""Rational proof of the entropy kernel bound on [.7,.999]."""
from fractions import Fraction as F
from functools import lru_cache

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def log_near_one(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    lower = 2*sum(z**k/k for k in range(1,32,2))
    return lower,lower+2*z**33/(33*(1-z*z))


L2,U2 = log_near_one(F(2))


@lru_cache(None)
def nlog(x):
    assert 0 < x <= 1
    j = 0
    while x < 1:
        x *= 2
        j += 1
    a,b = log_near_one(x)
    return j*L2-b, j*U2-a


def ent(x,k):
    return x*nlog(x)[k]+(1-x)*nlog(1-x)[k]


if __name__ == "__main__":
    assert nlog(F(1,1000))[0] > 6 and U2 < F(7,10)
    gamma = F(305,1000)
    for j in range(700,999):
        mid = F(2*j+1,2000)
        for side in (0,1):
            x = F(j+side,1000)
            derivative = nlog(mid)[side]-nlog(1-mid)[1-side]
            tangent = (2*x-gamma)*ent(mid,1) + (2*mid-gamma)*(x-mid)*derivative
            assert ent(x*x,0) > tangent
    print("PASS kernel bound on 299 intervals")
