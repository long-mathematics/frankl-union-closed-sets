"""Exact diagnostics for the decision-tree entropy bound. Python 3.10+."""
from math import comb, prod


def power(x):
    return x**x  # Includes 0^0 = 1.


def ratio(degrees, errors):
    """Return integers whose ratio is 2 raised to the unnormalized entropy bound."""
    return (prod(power(d + c) for d, c in zip(degrees, errors, strict=True)),
            prod(power(d) * power(c) for d, c in zip(degrees, errors, strict=True)))


def certify(rows, n, order, weight):
    """Construct omission witnesses using a bit that can vary from node to node."""
    free = (1 << n) - 1
    degrees = [sum(weight[x] for x in rows if x >> i & 1) for i in range(n)]
    errors = [0] * n

    def build(R, left):
        if len(R) == 1:
            return {R[0]: 0}
        varying = [i for i in range(n) if left >> i & 1 and
                   0 < sum(x >> i & 1 for x in R) < len(R)]
        i = varying[order(R) % len(varying)]
        bit = 1 << i
        L = [x for x in R if not x & bit]
        U = [x for x in R if x & bit]
        errors[i] += min(sum(weight[x] for x in side) for side in (L, U))
        A = build(L, left ^ bit)
        B = build(U, left ^ bit)
        matched = set()
        for x, s in A.items():
            y = next((y for y in U if y & x == x and not y & s), None)
            if y is not None:
                assert y not in matched and weight[y] >= weight[x]
                matched.add(y)
                A[x] |= bit
        return A | B

    W = build(rows, free)
    for x, s in W.items():
        assert not x & s
        assert all(y & s or x & y == y for y in rows)
    for i in range(n):
        assert sum(weight[x] for x, s in W.items() if s >> i & 1) <= errors[i]
    a, b = ratio(degrees, errors)
    assert power(sum(weight.values())) * b <= a * prod(map(power, weight.values()))


def small():
    families = runs = 0
    for mask in range(1, 1 << 16):
        R = [x for x in range(16) if mask >> x & 1]
        if any(not (mask >> (x | y)) & 1 for x in R for y in R):
            continue
        families += 1
        for order in (lambda r: 0, lambda r: -1, lambda r: sum(r) + len(r)):
            for w in ({x: 1 for x in R}, {x: 1 + x.bit_count() for x in R}):
                certify(R, 4, order, w)
                runs += 1
    print("Union-closed families on four points:", families, "weighted tree checks:", runs)


def rank_example():
    n = 18
    levels = (0, 8, 13, 15, 16, 17, 18)

    def N(k, j):
        return sum(comb(n - k, r - j) for r in levels if j <= r <= n - k + j)

    m, d = N(0, 0), N(1, 1)
    assert (m, d) == (53315, 26470)
    errors = [sum(comb(k, j) * min(N(k + 1, j), N(k + 1, j + 1))
                  for j in range(k + 1)) for k in range(n)]
    # Bound log2(x^x) by consecutive integers using exact bit lengths.
    def low(x):
        return power(x).bit_length() - 1
    gap = low(m) - sum(low(d + c) + 1 - low(d) - low(c) for c in errors)
    assert 5*gap > 2*m
    # Neither q = 1/2 nor optimizing one common q rules out these data.
    assert power(m) <= 2**(n*d + sum(errors))
    u, v = ratio([n*d], [sum(errors)])
    assert power(m)*v <= u
    print("Rank example:", m, "rows, degree", d)
    print("Errors:", *errors)
    print("Unmarked gap exceeds 2/5 bit per row. Both common-bias tests pass.")


def faces():
    rows = {64*x+y for x in range(64) for y in range(64)
            if x in (0, 63) or y in (0, 63)}
    rows.update((65, 130, 260))
    m = len(rows)
    assert m == 255 and 65 | 130 not in rows
    degrees = [sum(x >> i & 1 for x in rows) for i in range(12)]
    edges = [sum(x | 1 << i in rows for x in rows if not x >> i & 1)
             for i in range(12)]
    assert (min(degrees), max(degrees), min(edges)) == (126, 127, 64)
    a, b = ratio([126]*12, [64]*12)
    assert power(m)*b < a
    print("Four faces:", m, "rows, degree range", min(degrees), max(degrees))
    print("Even the complete-edge lower bounds on the errors pass the entropy test.")


if __name__ == "__main__":
    small()
    rank_example()
    faces()
