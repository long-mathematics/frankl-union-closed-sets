"""Exact checks for two-chains.md. Python 3.10+."""
from itertools import product
from math import prod, factorial

if not __debug__:
    raise RuntimeError("Enable assertions")


def grid_score(d, e, m, row, col):
    # Exp(de times the right side of (2)); row[i] is e-a_i.
    num, den = 1, 1
    for size, counts in ((d, row), (e, col)):
        for i in range(1, size):
            power = size * counts[i]
            num *= (size-i+1)**power
            den *= (size-i)**power
    assert m**(d*e)*den >= num


def subset(d, e):
    cases = 0
    for k in range(e):
        # Values multiplied by d. Integrate by counting unit intervals
        # after cutting [0,1) into d*e equal pieces.
        L = [1]*k + [d]*(e-k)
        high = sum(L[u//d] for u in range(e, d*e))
        for mask in range(0, 1 << e, 2):
            J = [j for j in range(e) if mask >> j & 1]
            den = prod(e-j+1 for j in J)
            num = prod(e-j for j in J)
            assert sum(L[j] for j in J)*(d-1)*den <= high*(den-num)
            cases += 1
    return cases


def factor(n, D):
    # Product scaled by n factorial.
    top = prod(n-i for i in D)
    bot = prod(n-i+1 for i in D)
    assert factorial(n) % bot == 0
    return top * (factorial(n)//bot)


def aggregates(d, e, a, b, rows, m):
    L = [factor(d, [i for i in range(d) if a[i] > j]) for j in range(e)]
    K = [factor(e, [j for j in range(e) if b[j] > i]) for i in range(d)]
    f, g = factorial(d), factorial(e)
    high = sum(L[u//d] for u in range(e, d*e))
    low = d*sum(L)-high
    for j in range(e):
        cells = sum(j in row for row in rows)
        assert cells*f >= (d-b[j])*L[j]
    for i in range(d-1):
        cost = sum(L[j] for j in range(e) if b[j] > i)
        assert cost*(d-1)*g <= high*(g-K[i])
    assert m*f*g*(d-1) >= low*g*(d-1)+high*sum(K[:-1])


def grids(d, e):
    count = full = 0
    # Include empty rows and columns via the extra label e or d.
    # Possible column minima must be realized and cannot wipe out
    # any prescribed row minimum. This also covers empty columns.
    for tail in product(range(e+1), repeat=d-1):
        a = (0,)+tail
        options = []
        for j in range(1, e):
            bound = a.index(j) if j in a else d
            options.append([i for i in range(bound+1) if i == d or a[i] <= j])
        for rest in product(*options):
            b = (0,)+rest
            rows = [set(j for j in range(a[i], e) if b[j] <= i)
                    for i in range(d)]
            assert all(min(row, default=e) == a[i] for i, row in enumerate(rows))
            assert all(min((i for i, row in enumerate(rows) if j in row),
                           default=d) == b[j] for j in range(e))
            m = sum(map(len, rows))
            grid_score(d, e, m, [e-v for v in a], [d-v for v in b])
            count += 1
            if e not in a and d not in b and d > 1:
                aggregates(d, e, a, b, rows, m)
                full += 1
    return count, full


def direct(d, e, n):
    # Each point can appear at any level, starting at 0, or never.
    def chains(size):
        for starts in product(range(size+1), repeat=n):
            yield [sum(1 << k for k, p in enumerate(starts) if p <= i)
                   for i in range(size)]
    count = 0
    for A, B in product(chains(d), chains(e)):
        m = len({x | y for x in A for y in B})
        left = [0]+[sum((A[s] | y) != (A[s-1] | y) for y in B)
                    for s in range(d-1, 0, -1)]
        right = [0]+[sum((B[s] | x) != (B[s-1] | x) for x in A)
                     for s in range(e-1, 0, -1)]
        grid_score(d, e, m, left, right)
        count += 1
    return count


if __name__ == "__main__":
    print("Step arrays and subsets", sum(subset(d, e)
          for e in range(2, 11) for d in range(2, e+1)))
    for e in range(1, 6):
        for d in range(1, e+1):
            count, full = grids(d, e)
            print("Grid", d, e, "families", count, "aggregate checks", full)
    print("Direct chain pairs on three points",
          sum(direct(d, e, 3) for e in range(1, 6) for d in range(1, e+1)))
    print("PASS")
