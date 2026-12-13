"""Check the separation of two rank tests with integer polynomials."""

from fractions import Fraction as F
from math import comb


def require(test):
    if not test:
        raise ArithmeticError('failed comparison')


def mul(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def simpler_test(n):
    # The coefficient array of (1+u)^d prod_r B_r times the slack.
    d = len(n)-1
    bases = {r: [min(n[s], comb(d-r, s-r)) for s in range(r, d+1)]
             for r in range(d+1) if n[r]}

    def polynomial(power, skip=None):
        value = [comb(power, i) for i in range(power+1)]
        for r, b in bases.items():
            if r != skip:
                value = mul(value, b)
        return value

    result = polynomial(d)
    for r in bases:
        for j, a in enumerate(polynomial(d-r, r)):
            result[r+j] -= n[r]*a
    require(min(result) >= 0 and max(result) > 0)
    print("Cleared polynomial degree bound", len(result)-1)
    print("Positive coefficients", sum(x > 0 for x in result), "negative", 0)


def stronger_test(n):
    d = len(n)-1
    r, t, c = 4, F(9, 25), F(2, 5)
    u = t/(1-t)
    # For s <= 13 charge upper elements. For s >= 14 charge lower ones.
    linear = [F(0)]*(d+1)
    linear[r] = 2*c
    for s in range(r, d+1):
        if s <= 13:
            linear[s] -= c*c*u**(s-r)*comb(s, r)
        else:
            linear[r] -= c*c*u**(s-r)*comb(d-r, s-r)
    linear = [v*t**r for v in linear]
    left = sum(a*b for a, b in zip(linear, n, strict=True))
    require(left > F('1.02679'))
    print("Stronger linear test, left side", left)
    # Round every coefficient down, using nonnegativity of the counts.
    scale = 10000
    coeffs = [(a*scale).__floor__() for a in linear]
    value = sum(a*b for a, b in zip(coeffs, n, strict=True))
    require(scale < value <= scale*left)
    print("Rounded coefficients", *coeffs)
    print("Rounded left side", value, "upper bound", scale)


if __name__ == "__main__":
    profile = [1, 0, 0, 0, 150, 1, 5, 5, 15, 0, 0, 0, 10, 0, 15, 1]
    require(sum(profile) == 203)
    simpler_test(profile)
    stronger_test(profile)
