"""Exact small checks of the adaptive moment bounds. Python 3.10 or later."""
from functools import cache
from itertools import combinations, combinations_with_replacement
from math import isqrt, prod

if not __debug__:
    raise RuntimeError("Enable assertions")

# A point type (c,d) represents q = d^2 / (c^2 + d^2).
TYPES = ((1, 1), (4, 3), (3, 4))
BITS = 48


def larger(x, y):
    # Compare x[0] + x[1]*sqrt(2) to the analogous y.
    a, b = x[0]-y[0], x[1]-y[1]
    if b < 0:
        a, b, x, y = -a, -b, y, x
    return x if a >= 0 or 2*b*b >= a*a else y


@cache
def optimum(rows, types):
    # Exact maximum over all trees and predictions for lambda = 1/2.
    # Scale factors at fair points by 2 and all other factors by 5.
    if not rows or not types:
        return len(rows), 0
    best = (0, 0)
    for i, (c, d) in enumerate(types):
        rem = types[:i] + types[i+1:]
        child = [[], []]
        for x in rows:
            child[(x >> i) & 1].append((x & ((1 << i)-1)) | ((x >> (i+1)) << i))
        a, b = optimum(tuple(child[0]), rem)
        e, f = optimum(tuple(child[1]), rem)
        if (c, d) == (1, 1):
            low = 2*(a-e+2*f), 2*(b-f+e)
            high = 2*(b+f), a+e
        else:
            low = 5*a+2*e, 5*b+2*f
            high = c*a+d*e, c*b+d*f
        best = larger(best, larger(low, high))
    return best


def radical_check(value, radicands):
    """Prove a+b*sqrt(2) <= sum(sqrt(t)) using integer bounds or equality."""
    a, b = value
    root = isqrt(2 << (2*BITS))
    upper = (a << BITS) + b*(root + int(b > 0))
    if upper <= sum(isqrt(t << (2*BITS)) for t in radicands):
        return
    for t in radicands:
        r = isqrt(t)
        if r*r == t:
            a -= r
        else:
            s = isqrt(t//2)
            assert t == 2*s*s
            b -= s
    assert (a, b) == (0, 0)


def stabilizer(rows, n):
    return sum(all(x | y in rows for x in rows) for y in range(1 << n))


def checks(n):
    profiles = {}
    for types in combinations_with_replacement(TYPES, n):
        # Each entry equals Pr(Y=y) times the square of the scale.
        profiles[types] = [
            prod(2 if c == d else (d if y >> i & 1 else c)**2
                 for i, (c, d) in enumerate(types))
            for y in range(1 << n)
        ]
    families = tests = strict = 0
    for mask in range(1, 1 << (1 << n)):
        rows = tuple(x for x in range(1 << n) if mask >> x & 1)
        if not all(mask >> (x | y) & 1 for x, y in combinations(rows, 2)):
            continue
        families += 1
        largest = [max((x for x in rows if x & y == x), default=-1)
                   for y in range(1 << n)]
        for types, mass in profiles.items():
            d = dict.fromkeys(rows, 0)
            for x, w in zip(largest, mass):
                if x >= 0:
                    d[x] += w
            radical_check(optimum(rows, types), list(d.values()))
            tests += 1
        # Fair probability of containing a row versus the stabilizer bound.
        covered = sum(x >= 0 for x in largest)
        lhs = covered*stabilizer(rows, n)
        rhs = len(rows) << n
        assert lhs <= rhs
        strict += lhs < rhs
    print(n, "points,", families, "families,", len(profiles), "bias profiles,",
          tests, "adaptive maxima checked")
    print("Strict coverage comparisons =", strict)


def obstruction():
    rows = tuple(x for x in range(32) if 0xecccf00c >> x & 1)
    assert all(x | y in rows for x, y in combinations(rows, 2))
    a, b = (tuple(x >> 1 for x in rows if x & 1 == j) for j in (0, 1))
    c, d, h = stabilizer(a, 4), stabilizer(b, 4), stabilizer(rows, 5)
    print("Child sizes and three stabilizer sizes =", len(a), len(b), c, d, h)
    assert (len(a), len(b), c, d, h) == (7, 8, 8, 12, 20)
    assert 2**15 * c**7 * d**8 < h**15


if __name__ == "__main__":
    checks(4)
    obstruction()
