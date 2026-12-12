"""Rational endpoint certificates for the weighted block argument."""
from fractions import Fraction as Q
from functools import cache

if not __debug__:
    raise RuntimeError("Enable assertions")


def natural(x):
    assert 1 <= x <= 2
    t = (x - 1)/(x + 1)
    a = sum(2*t**k/k for k in range(1, 33, 2))
    return a, a + 2*t**33/(33*(1-t*t))


SCALE = 10**10
L, H = natural(Q(2))


@cache
def log(x):
    x = Q(x)
    assert x > 0
    power = 0
    while x > 2:
        x /= 2
        power += 1
    while x < 1:
        x *= 2
        power -= 1
    a, b = natural(x)
    return (power + Q((a*SCALE)//H, SCALE), power - Q((-b*SCALE)//L, SCALE))


def power_upper(p):
    # Find a rational z with certified log2(z) >= p.
    a, b = SCALE, 8*SCALE
    assert 0 <= p < 3
    while b-a > 1:
        m = (a+b)//2
        if log(Q(m, SCALE))[0] >= p:
            b = m
        else:
            a = m
    assert log(Q(b, SCALE))[0] >= p
    return Q(b, SCALE)


def check(N, v, D):
    v, D = Q(v), Q(D)
    w = v+Q(1, N)
    h = -w*log(w)[1]-(1-w)*log(1-w)[1]
    assert h-log(2*N)[1]/(2*N) > D
    assert (Q("1.04")-D)/v < log(Q("1.1"))[0]
    xs = [2*v] + list(map(Q, ["1.04", "1.65", "1.85", "1.90", "1.92", "2"]))
    ts = list(map(Q, ["1", "1", "1.6", "2.1", "2.3", "2.4"]))
    margins = []
    for i, t in enumerate(ts):
        base = D + (Q(5, 2*N) if i == 0 else 0)
        for x in xs[i:i+2]:
            s = (Q(1, 2)+Q(".285")*(x-1) if i < 2
                 else Q(".75")-Q(".20075")*(2-x))
            K = x + (x/2)*log(1+t)[0] - s*log(1+1/t)[1]
            z = power_upper((x-base)/v)
            A = x+w*log(t)[1]
            B = log(1+t*z)[1]
            margins.append(K-max(A, B)-Q(1, N))
    assert len(margins) == 12 and min(margins) > Q(8, 100000)
    print("N", N, "d/n lower", v, "12 endpoints, minimum margin >=",
          (min(margins)*10**6)//1, "/ 1000000")


assert Q(1, 6)/log(Q(3, 2))[0] < Q(".285")
assert Q(1, 12)/log(Q(4, 3))[1] > Q(".20075")
assert Q(491, 510) > Q(".96")
assert sum((Q(".96")/Q("1.1"))**j for j in range(16)) > 6
assert 6**2 > 2**5
check(1000, ".510", ".99410")
check(2000, ".508", ".99670")
check(5000, ".506", ".99854")
check(50000, ".505", ".99975")
print("PASS")
