"""Rational comparisons and a finite check of the binary marking example."""

from fractions import Fraction as F
from itertools import product


def check(test):
    if not test:
        raise ArithmeticError("failed check")


def log_inverse(x):
    check(0 < x <= 1)
    t = (1 - x) / (1 + x)
    lo = 2 * sum(t**k / k for k in range(1, 57, 2))
    return lo, lo + 2 * t**57 / (57 * (1 - t*t))


lo2, hi2 = log_inverse(F(1, 2))


def entropy(x):
    a, b = log_inverse(x)
    c, d = log_inverse(1-x)
    return (x*a + (1-x)*c) / hi2, (x*b + (1-x)*d) / lo2


def parameters(a, independent):
    u, v = entropy(a)
    lo, hi = entropy(a*a)
    if not independent:
        lo = hi = F(1)
    d_lo = u - 1/a + (1-hi)/(4*a)
    d_hi = v - 1/a + (1-lo)/(4*a)
    check(d_lo <= d_hi < 0)
    check(1 + 2*a*d_lo > 0)
    return d_lo


def growth(a, q, independent):
    check(0 < q <= a < 1)
    return q*(2-q/a)/(1+q*parameters(a, independent))


def verify(a, q, independent):
    g = growth(a, q, independent)
    check(F(1, 2) < q < a)
    check(g < 1)
    check(1-a < (1-q)*entropy(a)[0])
    print("independent =", independent, "a =", a, "q* =", q,
          "growth at q* below", 10**9*g // 1 + 1,
          "/ 10^9, frequency below", 1-q)


def binary():
    # State is the number of marks on the two currently designated arms.
    law = [F(0), F(1), F(0)]
    for step in range(9):
        check(sum(law) == 1)
        check(law[1] == F(1, 2**step))
        check(law[1]+law[2] == (1 + F(1, 2**step))/2)
        nxt = [F(0)]*3
        for k, prob in enumerate(law):
            for i, j in product(range(2), repeat=2):
                nxt[int(i < k)+int(j < k)] += prob/4
        law = nxt
    print("Binary cross-union marking probabilities checked through round 8")


if __name__ == "__main__":
    verify(F("0.65858"), F("0.588922"), False)
    verify(F("0.616"), F("0.596009"), True)
    g = growth(F("0.6595"), F("0.575"), False)
    check(g < F("0.982582"))
    print("q = 0.575 and a = 0.6595 give growth below 0.982582")
    binary()
