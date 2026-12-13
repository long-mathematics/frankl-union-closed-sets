"""Outward rational bounds for the four comparisons in README.md."""
from fractions import Fraction as Q
from functools import cache

# Entries are q in ten-thousandths, lower a, upper a, b and k in thousandths.
TESTS = [
    (5983, 647, 745, 473, 1654),
    (5900, 674, 741, 470, 1644),
    (5750, 711, 731, 450, 1628),
    (5750, 731, 750, 360, 1580),
]
SCALE = 10**14
TERMS = 16


@cache
def series(t):
    """Round down the first TERMS of ln t, 1 <= t <= 2."""
    assert 1 <= t <= 2
    u = (t-1)/(t+1)
    x, y = u.numerator, u.denominator
    a, b = 2*SCALE*x, y
    total = 0
    for j in range(TERMS):
        total += a // ((2*j+1)*b)
        a *= x*x
        b *= y*y
    return Q(total, SCALE)


# Less than one last-place unit for the entire tail by a geometric sum.
assert 2*Q(1, 3)**(2*TERMS+1)/(1-Q(1, 9)) < Q(1, SCALE)
ERR = Q(TERMS+1, SCALE)
L = series(Q(2))
U = L+ERR


@cache
def neg(t):
    """Lower and upper bounds on -ln t."""
    assert 0 < t <= 1
    n = 0
    while 2*t < 1:
        n += 1
        t *= 2
    # t is 1 or in [1/2,1].  Use a positive series for 1/t.
    return n*L + series(1/t), n*U + series(1/t) + ERR


@cache
def h(t):
    assert 0 <= t <= 1
    if not t or t == 1:
        return Q(0), Q(0)
    return tuple(t*v+(1-t)*w for v, w in zip(neg(t), neg(1-t)))


def d(y, a, endpoint):
    return y*neg(a)[endpoint]+(1-y)*neg(1-a)[endpoint]-h(y)[1-endpoint]


def info(q, lo, hi, b, k, n=512):
    ts = [Q(j, n) for j in range(n+1)]
    # (-ln t)/(1-t), decreasing in t, evaluated on positive grid points.
    v = [neg(t)[0]/(1-t) if t < 1 else Q(1) for t in ts[1:]]
    gap = Q(1)
    for j in range(lo, hi):
        p = q/Q(j+1, 1000)
        r = Q(2*(j-3)-1000, 1000)
        for i in range(n):
            # Lower bound j(t,r)/(t(1-t)).  The final sum uses positive
            # powers through degree 7 of r.  Its coefficients increase in t.
            geom, tail = Q(0), Q(0)
            for power in range(2, 8):
                geom = 1+ts[i]*geom
                tail += geom*r**power/(power*(power-1))
            cost = (2-k)*(v[i]+v[n-i-1])+b*(r*v[i]+tail)
            gap = min(gap, (1+p-ts[i+1])*cost-2*U)
    return gap


def main(q0, lo, hi, b0, k0):
    q, l, r, b, k = map(Q, (q0, lo, hi, b0, k0),
                       (10000, 1000, 1000, 1000, 1000))
    assert Q(1, 2) < q < l < r <= Q(3, 4)
    assert 2*q < k and 1+b < k < 2
    assert k-2*b < 2*q/(2-l)
    assert k > 4*q/(1+l) and k-2*b <= 3*q/2
    assert k*neg(1-l)[0]-2*q/l*neg(1-l*l)[1]-2*b*U > 0
    # R increases throughout this a-interval.
    for j in range(lo, hi):
        x, y = Q(j, 1000), Q(j+1, 1000)
        assert (q*(neg(y*y)[0]-neg(1-y*y)[1]*(1+1/(y*y))) +
                (1+b)*(neg(1-x)[0]-neg(x)[1])) > 0

    def base(a):
        return q/a*h(a*a)[0]+b*L-(1+b)*h(a)[1]

    # h(a)/(1-a) increases.
    end = (1-r)*((k-1-b)*h(l)[0]/(1-l)-b*U)
    gap = info(q, lo, hi, b, k)
    high = Q(1)
    for j in range(lo, hi):
        a = Q(j+1, 1000)
        u = base(Q(j, 1000))
        def lower(y, z, depth=0):
            f = ((k-q/a*(2*a-1))*d(y, a, 0)
                 - q/a*(d(a*y, a*a, 1)+2*(1-a)*d(y/2, a/2, 1)))
            result = u+f-b*(U-h(2*z-1)[0])
            if result >= Q(1, 10000) or depth == 14:
                return result
            t = (y+z)/2
            return min(lower(y, t, depth+1), lower(t, z, depth+1))

        high = min(high, lower(Q(3, 4), Q(1)))
    row = [gap, base(l), end, high]
    print(q0, lo, hi, *(int(x*10**7) for x in row), flush=True)
    assert gap > 0 and min(row[1:]) >= Q(1, 10000)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    print("q*10000 lo*1000 hi*1000 info floor endpoint high (lower bounds * 10^7)")
    for test in TESTS:
        main(*test)
