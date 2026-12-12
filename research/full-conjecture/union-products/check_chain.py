"""Exact checks of the chain and binary-factor inequalities."""
from functools import cache
from itertools import product
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def up(N, B):
    return sum(any(not x & ~y for x in B) for y in range(N))


def grid(d, n):
    """Append every possible max-closed level stable under all lower levels."""
    N = 1 << n
    families = []
    for mask in range(1 << N):
        a = frozenset(x for x in range(N) if mask >> x & 1)
        if all(x | y in a for x in a for y in a):
            families.append(a)

    @cache
    def next_levels(C):
        return [(B, C | B, up(N, B)) for B in families
                if all(x | y in B for x in C for y in B)]

    @cache
    def step(j, a, b, m, r, q):
        u = d-j
        # exp(V_j)=(u*b+r-b)/(u*b) and likewise for V_{j-1}.
        num = ((u-1)*b+r)*(u+1)*a
        den = u*b*(u*a+m)
        left = num**(d*N) * b**(j*N) * u**(d*q)
        right = den**(d*N) * a**(j*N) * (u+1)**(d*q)
        assert left >= right

    def visit(j, C, m, sizes, num, den):
        if j == d:
            assert m**(d*N)*den**d >= sizes**N*num**d
            return 1
        u = d-j
        count = 0
        for B, D, q in next_levels(C):
            k = m+len(B)
            step(j, len(C), len(D), m, k, q)
            count += visit(j+1, D, k, sizes*len(D), num*(u+1)**q, den*u**q)
        return count

    count = sum(visit(1, A, len(A), len(A), 1, 1) for A in families if 0 in A)
    return count, step.cache_info().currsize


def direct(points, d, n):
    """T0 is empty after suppressing fixed points. Each point has an entry time."""
    N = 1 << n
    count = 0
    for entry in product(range(1, d+1), repeat=points):
        T = [sum(1 << i for i, start in enumerate(entry) if start <= j)
             for j in range(d)]
        for G in product(range(1 << points), repeat=n):
            binary = [0]
            for g in G:
                binary += [x | g for x in binary]
            out = [[x | t for x in binary] for t in T]
            m = len(set().union(*out))
            changes = sum(row[x] != row[x ^ (1 << i)]
                          for i in range(n) for x in range(N) for row in out)
            num = 1 << changes
            den = 1
            for s in range(1, d):
                q = sum(a != b for a, b in zip(out[s-1], out[s]))
                num *= (s+1)**(d*q)
                den *= s**(d*q)
            assert m**(d*N)*den >= num
            count += 1
    return count


if __name__ == "__main__":
    for d, n in [(3, 3), (4, 2), (5, 2), (8, 1)]:
        count, steps = grid(d, n)
        print("Chain", d, "bits", n, "closed grids", count, "step tuples", steps)
    for points, d, n in [(3, 3, 3), (3, 4, 2), (3, 5, 2), (4, 3, 2)]:
        print("Points", points, "chain", d, "bits", n, "lists", direct(points, d, n))
    print("PASS")
