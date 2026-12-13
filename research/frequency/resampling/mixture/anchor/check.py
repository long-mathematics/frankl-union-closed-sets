"""Rational checks for the fixed-parent bound. No optimization packages."""
from fractions import Fraction as F
from math import factorial


def require(ok):
    if not ok:
        raise ArithmeticError("comparison failed")


def main():
    q, s, t, eps = F(59823200, 10**8), F(16, 1000), F(26, 1000), F(1, 50000)
    k0, k1, start = F(191, 250), F(17, 20), F(1, 8000)
    a, b = k0 + F(3, 4), k1 + F(3, 4)
    total = 1 + k0 + s * (1 + k1) + 2*t
    require(total == F(2307, 1250))
    require(F(618, 1000)**2 + F(618, 1000) < 1)
    # The extra square for m, m' >= 0.999.
    delta = F(24, 100)
    require(1-F(999, 1000)**2 < F(45, 1000)**2)
    require(3-2*F(45, 1000) > F(8, 3)+delta)
    require(sum(F(73, 10)**i/factorial(i) for i in range(22)) > F(4000, 3))
    require(1-q-4*start > 0)

    upper = F(694, 1000)
    x = F(1, 3)
    require(2*sum(x**i/i for i in range(1, 20, 2))
            + 2*x**21/(21*(1-x*x)) < upper)
    u, v, w = F(3763, 1000), F(2545, 1000), F(1126, 1000)
    eta = 8*(1-q)/(3*(1+q)*upper)
    extra = (1-q-4*start)**2*delta/((1-q*q)*upper)
    require(a*(1+u*u+v*v+w*w) < F(589, 100)**2)
    require(u*u*eta > F(3698, 1000)**2)
    require(w*w*extra > F(331, 1000)**2)
    require(2*upper < F(118, 100)**2)
    r = F(488, 1000)
    require(v*v*s*b/upper > r*r)
    # Upper bound for exp(1/20), using j! >= 2 from j = 2.
    step = F(105132, 100000)
    z = F(1, 20)
    require(1 + z + z*z/(2*(1-z)) < step)
    require(step**46 < 10)
    bound = 7
    for i in range(23, 150):
        p = F(2192 if i < 73 else 1861, 1000)
        x = F(i, 10)
        factor = F(118, 100)*step**(i+1)/(x+F(9, 10))
        left = p-bound/factor
        require(left <= 0 or left*left < r*r*(x+F(1, 10)))
    require(F(1861, 1000)**2 < r*r*F(151, 10))
    print("Two independent-pair squares, 127 intervals and the tail from 15 passed.")
    slack = 2*q*a + t*F(2618, 1000)*q - total - eps - bound**2*start
    require(slack > 0)
    print("Very small entropy surplus per unit of entropy at least", slack)
    threshold = (1-q)*(total+eps)/total
    old = F(1935227827741, 4817828000000)
    require(threshold == F(4634444101, 11535000000))
    require(threshold > F(40177235379, 10**11))
    print("Frequency threshold", threshold)
    print("Increase over ordered comparison", threshold-old)


if __name__ == "__main__":
    main()
