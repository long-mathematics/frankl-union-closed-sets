"""Exact lower bounds for a degree-three point in a linear k-uniform system."""
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
from fractions import Fraction as Q
from functools import lru_cache
from math import comb

B = Q(3, 4)
SCALE = 10**8


def floor8(x):
    return Q((x * SCALE) // 1, SCALE)


@lru_cache(None)
def terms(p, A):
    return tuple((Q(comb(p, i), 2**(p+i)), A**(p-i))
                 for i in range(p+1))


def coverage(p, A, t, z=Q(1)):
    return sum(w * min(z, t / a) for w, a in terms(p, A))


def charge(p, A, lam):
    # Minimum of lam*t - coverage(p,A,t) for A**p <= t <= 1.
    return min(lam*t - coverage(p, A, t) for _, t in terms(p, A))


def survival(k, s, a):
    # a[s] lower bounds survival when the deleted point is in at
    # most two generators, each of size at least s+1.
    q = 1 - (1-B**s)**2
    loss = q / (1+q)
    A = a[s-1]
    if A < Q(2, 3):
        return floor8(1-loss)
    C = a[max(0, s-2)]
    D = 2 + 2 * min(charge(p, C, Q(1, 2)) for p in range(s, k))
    assert D > 0
    points = sorted({A**j for j in range(k)})
    knots = set(points)
    # On each segment f(t)=coverage(s,A,t) is affine. The second
    # coverage term changes slope only where 1-f(t)=t/A**j.
    for l, r in zip(points, points[1:]):
        fl = coverage(s, A, l)
        fr = coverage(s, A, r)
        for _, power in terms(s, A):
            vl, vr = fl + l/power - 1, fr + r/power - 1
            if vl < 0 < vr:
                knots.add(l - vl*(r-l)/(vr-vl))
    worst = Q(0)
    for t in knots:
        f = coverage(s, A, t)
        numerator = f + coverage(s, A, t, 1-f)
        worst = max(worst, f/(1+t), numerator/(1+D*t))
    return floor8(1-min(loss, worst))


def check(k):
    a = [Q(1, 2)]
    for s in range(1, k):
        a.append(survival(k, s, a))
    p = k-1
    r2 = 1 + charge(p, a[k-3], Q(1, 3))
    r1 = 1 + 2 * charge(p, a[k-2], r2/2)
    assert r1 > 0 and r2 > 0
    odds = 3 * r1 * a[k-1]**p
    frequency = floor8(odds / (1+odds))
    assert frequency > Q(1, 2)
    return a, frequency


def show(x):
    return f"{int(x*SCALE)//SCALE}.{int(x*SCALE)%SCALE:08d}"


if __name__ == "__main__":
    print("k  a[k-3]     a[k-2]     a[k-1]     frequency")
    for k in range(8, 16):
        a, f = check(k)
        print(k, *(show(v) for v in a[-3:]), show(f))
    print("PASS 8 15")
