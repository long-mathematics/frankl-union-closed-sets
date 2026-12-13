"""Verify the constants in limits.md using only rational arithmetic."""

from fractions import Fraction as F


def check(test):
    if not test:
        raise ArithmeticError('failed inequality')


def log_bounds(x):
    # 0 < x <= 1.  Compute log(1/x) by a positive series.
    check(0 < x <= 1)
    t = (1 - x) / (1 + x)
    lo = 2 * sum(t**j / j for j in range(1, 49, 2))
    return lo, lo + 2 * t**49 / (49 * (1 - t*t))


lo2, hi2 = log_bounds(F(1, 2))
upper = F(694, 1000)


def entropy(a):
    b = 1 - a
    l, u = log_bounds(a)
    r, s = log_bounds(b)
    return (a*l + b*r) / hi2, (a*u + b*s) / lo2


def verify(label, a, k, lines, threshold):
    h = entropy(a)[0]
    check(F(1, 2) < threshold < a)
    for c, slope in lines:
        check(c >= 0 and slope >= 0)
        check(c + slope*threshold/a < h)
        check(c + slope <= 1)
    check(1 - a < (1 - threshold)*h)
    print(label, "a =", a, "price floor =", k, "frequency below", 1-threshold)


def uniform(a, k, threshold):
    r = F(19, 40)
    m = ((1-a)/(1-r))**2
    b = r + (a-r)**2/(1-r) + m*(F(1, 2)-r) - F(1, 2)
    check(b > 0)
    delta = 2*b*b*k / (upper*(k+m*m))
    c = 1 / (2*(1+k))
    verify("Uniform", a, k, [(0, 1), (c, 1-c-delta/(1+k)),
                              (c/2, 1-c/2)], threshold)


def weighted(a, k, threshold):
    c = (F(1, 2) + upper/(16*k))/(1+k)
    verify("Weighted", a, k, [(c, 1-c)], threshold)


def fixed():
    a = F(627, 1000)
    k0, k1, s = F(191, 250), F(17, 20), F(11, 500)
    d = 1+k0+s*(1+k1)
    c = (1+s)/(2*d)
    slope = (1 + k0*entropy(a*a)[1] + s*(1+k1))/d - c
    verify("Fixed mixture", a, k0, [(c, slope)], F(59756, 100000))


def main():
    check(hi2 < upper)
    k = F(3, 4)
    fixed()
    uniform(F(672, 1000), k, F(59394, 100000))
    uniform(F(64, 100), F(1, 8), F(57535, 100000))
    weighted(F(656, 1000), k, F(58723, 100000))
    weighted(F(636, 1000), F(2, 5), F(57519, 100000))
    a, q, threshold = F(64, 100), F(575, 1000), F(5902, 10000)
    uniform(a, k, threshold)
    correlation = (threshold-q)/(a-q)
    check(correlation > F(2338, 10000))
    print("Correlation needed above", correlation)


if __name__ == '__main__':
    main()
