"""Finite consistency checks for the exact-size window paper (Python 3).
None of these numerical tests is needed in the proof.
"""

from itertools import product
from math import comb, exp, log

A = log(2)


def kernel(z, beta):
    """Midpoint quadrature for J_beta(1/2,z) and an analytic lower bound."""
    q = 0.5
    delta = z - q
    step = delta / 512
    total = 0
    for i in range(512):
        r = q + (i + 0.5) * step
        total += q / r**2 * (1 - (log(z) / log(r))**(1 / beta))
    bound = q * delta**2 / (2 * z**2 * (beta * q * A + delta))
    assert total * step >= bound - 1e-10
    return total * step


def cost_tests():
    families = examples = trials = 0
    cache = {}
    for mask in range(1, 256):
        rows = [i for i in range(8) if (mask >> i) & 1]
        n = len(rows)
        if n < 2 or any(x | y not in rows for x in rows for y in rows):
            continue
        families += 1
        assert 2 * max(sum((x >> j) & 1 for x in rows) for j in range(3)) >= n
        for weights in product(range(1, 5), repeat=n):
            examples += 1
            m = sum(weights)
            high = max(sum(w for w, x in zip(weights, rows) if (x >> j) & 1)
                       for j in range(3))
            if high * 2 >= m:
                continue
            trials += 1
            z = 1 - high / m
            lam = n / m
            beta = 1 - lam
            div = sum(w * log(w * lam) for w in weights) / m
            extra = sum((w - 1) * log((w - 1) * n / (m - n))
                        for w in weights if w > 1) / m
            assert div - 1e-12 <= extra <= div - beta * log(beta) - lam * log(lam) + 1e-12
            assert div - log(lam) >= 2 * A * beta - 1e-12
            for scale, observed in ((1, div), (beta, extra)):
                key = z, scale
                if key not in cache:
                    cache[key] = kernel(z, scale)
                assert observed + 1e-8 >= log(n) * cache[key]
    print("Three-bit union-closed alphabets of size at least two:", families)
    print("Positive integer weight vectors in {1,2,3,4}:", examples)
    print("Cases below half passing mixture, kernel and secant tests:", trials)


def event_tests():
    cases = pairs = 0
    for k, j, free in [(2, 3, 2), (3, 3, 1), (4, 2, 2)]:
        n = k * j + free
        blocks = [((1 << k) - 1) << (k * i) for i in range(j)]
        rows = {x for x in range(1 << n) if any(x & b == b for b in blocks)}
        assert len(rows) == 2**n - (2**k - 1)**j * 2**free
        for x in rows:
            for y in rows:
                assert x | y in rows
                pairs += 1
        for v in (0.25, 0.4, 0.5):
            weights = {x: v**x.bit_count() * (1 - v)**(n - x.bit_count()) for x in rows}
            density = sum(weights.values())
            assert abs(density - (1 - (1 - v**k)**j)) < 1e-12
            for i in range(n):
                prob = sum(w for x, w in weights.items() if x & (1 << i)) / density
                gain = v**k * (1 - v) * (1 - v**k)**(j - 1) / density if i < k * j else 0
                assert abs(prob - v - gain) < 1e-12
        for i in range(n):
            bit = 1 << i
            independent_rows = {x for x in rows if any(x & b == b and not b & bit
                                                        for b in blocks)}
            assert len(rows - independent_rows) <= 1 << (n - k)
            for d in range(n + 1):
                light = [x for x in independent_rows if x.bit_count() <= d]
                diff = len(light) - 2 * sum(bool(x & bit) for x in light)
                assert diff == sum(x.bit_count() == d and not x & bit for x in independent_rows)
                cases += 1
    print("Union pairs in the block constructions:", pairs)
    print("Exact boundary identities:", cases)


def expansion_tests():
    for beta in (1/4, 1/2, 3/4, 1):
        for exponent in (5, 10, 15, 20):
            delta = 2**(-exponent)
            ratio = kernel(0.5 + delta, beta) / (2 * delta**2 / (A * beta))
            assert abs(1 - ratio) < 5 * delta / beta
    print("Kernel expansion tests: 16")
    for n in (100, 1000, 10000, 100000):
        x = 1.5
        d = int((n - x * n**0.5) / 2)
        approx = n**0.5 * (comb(n - 1, d) / (1 << (n - 1)))
        assert abs(approx - 2 * exp(-x*x / 2) / (2 * 3.141592653589793)**0.5) < 2 / n**0.5
    print("Unbiased binomial boundary checks: 4")


if __name__ == "__main__":
    cost_tests()
    event_tests()
    expansion_tests()
