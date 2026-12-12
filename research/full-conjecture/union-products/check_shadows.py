"""Exact arithmetic for the layer comparison and its examples."""
from fractions import Fraction as Q
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")


def log_interval(x):
    # Natural log for rational 1 <= x <= 5. All summands are positive.
    assert 1 <= x <= 5
    t = (x-1)/(x+1)
    low = 2*sum(t**i/i for i in range(1, 101, 2))
    return low, low+2*t**101/(101*(1-t*t))


l2, u2 = log_interval(Q(2))


def bits(x):
    l, u = log_interval(x)
    return l/u2, u/l2


def entropy(x):
    a, b = bits(1/x)
    c, d = bits(1/(1-x))
    return x*a+(1-x)*c, x*b+(1-x)*d


def threshold(n, k):
    d = n-k
    assert 1 <= k <= n//2
    # j=d needs a full extra factor of 2.
    for j in range(d, n+1):
        a, b = d+j+1, 2*n-d-j+1
        total = sum(comb(n, s)*a**s*b**(d-s) for s in range(d+1))
        if total < 2**(2*j+(j == d))*b**d:
            return False
    return True


def large():
    v, x = Q(9, 16), Q(28683, 20000)
    assert entropy(v)[0]+v*bits(x/(2-x))[0]-2*(x-v) > Q(105, 10**6)
    assert 0 <= 2*v/(x*(2-x)*u2)-2
    assert 2*v/(x*(2-x)*l2)-2 <= Q(1, 100000)
    assert l2 > Q(69, 100) and u2 < Q(7, 10)
    assert 1-Q(58, 100)/l2 > Q(2, 5)**2
    assert (Q(42, 58)*Q(7, 3))**10 > 2**7
    assert Q(5, 3)**10 > 2**7
    assert Q(10000, 1)**2 < 2**25*(Q(27, 10)*Q(69, 100))**2
    assert Q(7, 10)+Q(27, 10)*Q(33, 16) > Q(25, 4)


def obstruction():
    # Explicit witness to the version allowing non-union-closed families.
    n, d, r, B = 5000, 2750, 3870, 512
    # Complement sizes in H are 0,...,d and n.
    ell, omissions = 1, n
    mass, incomplete = 0, 0
    a = 1
    for i in range(d+1):
        ell += a
        omissions += i*a
        mass += a << i
        incomplete += (i*a) << i
        a = a*(n-i)//(i+1)
    top = comb(n, r) << r
    mass += top
    incomplete += r*top
    assert mass**11 < ell**17
    assert Q(11, 17)*Q(2*B-1, 2*B)*Q(incomplete, n*mass) > 1-Q(omissions, n*ell)
    assert d < r-1 < r <= n
    print("Nonclosed obstruction", n, d, r, B, "passed")
    # Limiting example closer to the linear threshold.
    v, x, t, B = Q(554, 1000), Q(773, 1000), Q(6469, 10000), 16384
    assert entropy(v)[1]+v < entropy(x)[0]+x
    assert t*(entropy(x)[1]+x) < 1
    assert t*x*Q(2*B-1, 2*B) > Q(1, 2)
    print("Limiting obstruction passed")


large()
print("Uniform bound constants passed")
first = []
for k in range(2, 59):
    target = (16*k+6)//7+6
    n = next(n for n in range(2*k, target+1) if threshold(n, k))
    assert n <= target
    first.append(n)
print("First passing n for k = 2 through 58")
print(*first)
obstruction()
print("PASS")
