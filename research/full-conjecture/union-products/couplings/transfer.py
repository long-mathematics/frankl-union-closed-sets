"""Finite transfer checks. Entropies are compared after clearing denominators."""
from fractions import Fraction as Q
from itertools import product
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions.")


def expH(counts):
    """2^(n H) for an empirical law with n samples."""
    n = sum(counts)
    return Q(n**n, prod(c**c for c in counts))


def bit(z, i):
    return tuple(sum(c for j, c in enumerate(z) if int(bool(j & i)) == b) for b in (0, 1))


def laws(n):
    for a, b, c in product(range(n+1), repeat=3):
        if a+b+c <= n:
            yield (a, b, c, n-a-b-c)


def stats(z):
    # The first and second weights are charged in order 1,2.
    initial = expH(bit(z, 1))
    h = expH(z)
    return (h, initial, h/initial, initial*expH(bit(z, 2))/h,
            bit(z, 1)[0], bit(z, 2)[0], sum(min(bit(z, i)) for i in (1, 2)))


def pairs(n):
    grid = {x: stats(x) for x in laws(n)}
    for x, y in product(grid, repeat=2):
        z = [0]*4
        for i, j in product(range(4), repeat=2):
            z[i | j] += x[i]*y[j]
        hz, _, _, cz, *_ = stats(z)
        _, ax, bx, cx, sx, tx, mx = grid[x]
        _, ay, by, cy, sy, ty, my = grid[y]
        # Data processing for the divergence from independent blocks.
        assert cz <= (cx*cy)**n
        xside, yside = ax**sy*bx**ty, ay**sx*by**tx
        assert hz >= max(xside, yside)
        # The estimate just before using the cutoff in (7).
        assert hz * 2**(3*n*(mx+my)) >= xside*yside
    print("Independent pairs, projection and block inequalities", len(grid)**2)


def stationary(n):
    nonstationary = 0
    for x in laws(n):
        # An explicit profitable exchange for every inadmissible law.
        witness = next(((i, j) for i, j in product(range(4), repeat=2)
                        if x[j] and x[i] > x[i | j] and ((i | j) == j or not x[i | j])), None)
        assert (witness is None) == all(not x[j] or x[i] <= x[i | j]
                                        for i, j in product(range(4), repeat=2))
        if witness is None:
            continue
        i, j = witness
        z = [8*n*n*c for c in x]
        z[i] -= 1
        z[j] -= 1
        z[i | j] += 2
        assert min(z) >= 0 and sum(z) == 8*n**3
        assert expH(z) > expH(x)**(8*n*n), (i, j, x, z)
        nonstationary += 1
    print("Strict entropy gains off admissible laws", nonstationary)


def cutoff():
    # Include numbers on, just above and just below the thresholds.
    v = {Q(0), Q(1), Q(2)}
    for k in range(1, 26):
        v.update(Q(a, 100*2**k) for a in (99, 100, 101))
    for a, b in product(v, repeat=2):
        x, y = sorted((a, b))
        assert sum(x for k in range(1, 26) if x <= Q(1, 2**k) < y) <= 2*y
    print("Mixed cutoff tests", len(v)**2)


pairs(6)
stationary(6)
cutoff()
