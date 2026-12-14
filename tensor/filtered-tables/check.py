"""Exact comparisons for the chain example, using only Python's standard library."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt


def require(condition):
    if not condition:
        raise ArithmeticError("failed comparison")


def sqrt_bounds(x):
    scale = 10**12
    n = isqrt((scale*scale*x.numerator)//x.denominator)
    require(n*n <= scale*scale*x < (n+1)**2)
    return F(n, scale), F(n+1, scale)


def log_bounds(x):
    if x < 1:
        lo, hi = log_bounds(1/x)
        return -hi, -lo
    if x > 2:
        a, b = log_bounds(F(2))
        c, d = log_bounds(x/2)
        return a+c, b+d
    t = (x-1)/(x+1)
    require(0 <= t <= F(1, 3))
    lo = 2*sum(t**d/d for d in range(1, 30, 2))
    return lo, lo+2*t**31/(31*(1-t*t))


def interval(lo, hi):
    scale = 10**9
    return f"[{int(scale*lo)/scale:.9f}, {(int(scale*hi)+1)/scale:.9f}]"


def main():
    n = 20
    rows = [(1 << i)-1 for i in range(n)]
    counts = Counter(x | y for x in rows for y in rows)
    require([counts[x] for x in rows] == list(range(1, 40, 2)))
    single = {}
    for j in range(n):
        if not j:
            single[j] = log_bounds(F(n))
            continue
        tau = F(j*j, n*n)
        require(sum(counts[rows[i]] for i in range(j)) == n*n*tau)
        z = F(j, n+j)
        require(z*j/(n-j+z*j) == tau)
        a, b = log_bounds(n-j+z*j)
        c, d = log_bounds(z)
        single[j] = (a-tau*d, b-tau*c)
    lo, hi = single[8]
    require(all(a > hi for j, (a, _) in single.items() if j != 8))
    require(lo > F("2.85970"))
    print("Best single bound at j=8", interval(lo, hi))

    z, w = F(3, 13), F(11, 31)
    r, a, b = 1+6*z, 7*w, 1+4*w
    require(a/r > b/5 and a+b == 1+11*w)
    require(r*a == F(77, 13) and 5*b == F(375, 31))
    # One pivot per bottom block. Mix uniformly over the specified pivots.
    x = [z+(1-z)/7]*7+[F(1)]*13
    y = [w]*7+[w+(1-w)/5]*5+[F(1)]*8
    require(sum(x) == 14+6*z and sum(y) == 9+11*w)
    require(all(x[i]*y[i] == r*a/49 for i in range(7)))
    require(all(x[i]*y[i] == 5*b/25 for i in range(7, 12)))
    u, v = sqrt_bounds(r*a)
    c, d = sqrt_bounds(5*b)
    low = log_bounds(8+u+c)[0]
    high = log_bounds(8+v+d)[1]
    for i, price in [(6,z), (11,w)]:
        l, h = log_bounds(price)
        low -= F(i*i, 2*n*n)*h
        high -= F(i*i, 2*n*n)*l
    require(high < F("2.85543") and lo-high > F("0.00427"))
    print("Joint bound at j=6,11", interval(low, high))
    print("Advantage in nats", interval(lo-high, hi-low))


if __name__ == "__main__":
    main()
