"""Enumerate admissible balanced Walsh spectra for a violation on eight bits."""

from functools import cache
from math import comb, isqrt

N = 256
C = tuple(comb(8, j) for j in range(9))
COST = (0, 0, 0, 0, 4, 8, 8, 16, 12)


def choose(n, j):
    return comb(n, j) if 0 <= j <= n else 0


K = tuple(tuple(sum((-1)**s * choose(i, s) * choose(8-i, j-s)
                    for s in range(j+1)) for i in range(9)) for j in range(9))


@cache
def edges(k):
    return sum(x.bit_count() for x in range(k))


@cache
def antipodal_bound(k):
    return 2 * edges(k) - min(k, N-k)


def enumerator(basis):
    span = [0]
    for row in basis:
        assert row not in span
        span += [v ^ row for v in span]
    return tuple(sum(v.bit_count() == j for v in span) for j in range(9))


# Coordinate masks 1 and 2 mark the distinguished pair in each linear code.
# The last three generators of the 32-word code are the simplex forms on
# six nonzero binary triples (column 111 is omitted).
CODES = {
    8: [enumerator((1, 2, 252)), enumerator((1, 2, 124))],
    32: [enumerator((1, 2, 84, 152, 224))],
}
SIMPLEX = enumerator((85, 102, 120, 128))
assert SIMPLEX == (1, 1, 0, 0, 7, 7, 0, 0, 0)
assert CODES[32][0] == (1, 2, 1, 4, 11, 10, 3, 0, 0)


def G(h, a):
    r = a % h
    return a*a + r*(h-r)


def point_cost(h, k, a):
    if h == 0:
        return G(64, a)
    return 2 * (G(h//2, (k+a)//2) + G(h//2, (k-a)//2))


# x prices the second moment; all three column-cost prices are nonnegative.
PRICES = ((-4,1,0,3), (-16,1,12,3))


@cache
def price_minimum(k, prices):
    x,y,z,w = prices
    return min(x*a*a + y*point_cost(0,k,a) + z*point_cost(8,k,a) + w*point_cost(32,k,a)
               for a in range(k%4,k+1,4))


def pair_moments(k, u):
    # Ten times the aggregate upper bounds on each cost over the 28 pairs.
    budgets = {0: 10*sum(comb(j,2)*u[j] for j in range(2,9))}
    for h, profiles in CODES.items():
        budgets[h] = min(sum(count*(280//C[j])*u[j] for j,count in enumerate(profile))
                         for profile in profiles)
    for prices in PRICES:
        x,y,z,w = prices
        bound = 10*x*u[2] + y*budgets[0] + z*budgets[8] + w*budgets[32]
        if bound < 280*price_minimum(k,prices):
            return False
    return True


def spectra(k):
    """Yield candidate (U0,...,U8) for a strict violation, balanced and |A|=k."""
    if k < 0 or k > 128 or k % 2:
        raise ValueError('k must be even and between 0 and 128')
    target = antipodal_bound(k)
    scalar = 128*(9*k-2*edges(k)) - 2*k*(256-k)
    u = [k*k,0]+[0]*7
    base = [4*C[j] if (k*(1-j))%4 == 2 else 0 for j in range(9)]
    stride = [32 if v else 16 for v in base]
    for delta in range(2,k+1,2):
        d = target+delta
        budget = 2*scalar - 5*N*delta
        if budget < 0:
            break
        degree_moment = 128*(8*k-d) - 2*k*(256-k)

        def extend(level, remaining):
            if level >= 4:
                for value in range(base[level], remaining//COST[level]+1, stride[level]):
                    if level == 8 and isqrt(value)**2 != value:
                        continue
                    u[level] = value
                    yield from extend(level-1, remaining-COST[level]*value)
                return
            u[3] = degree_moment-sum((j-2)*u[j] for j in range(4,9))
            u[2] = N*k-k*k-sum(u[3:])
            if any(u[j]<base[j] or (u[j]-base[j])%stride[j] for j in (2,3)):
                return
            r = k%16
            if 4*u[4]+5*u[5] < 40*r*(16-r):
                return
            distance = [sum(c*v for c,v in zip(row,u)) for row in K]
            assert distance[0] == N*k and distance[1] == N*d
            if any(v<0 or v%(2*N) or v>N*k*C[j] for j,v in enumerate(distance) if j):
                return
            t = distance[8]//N
            if d+t>2*edges(k) or 2*d>antipodal_bound(t)+antipodal_bound(2*k-t):
                return
            if pair_moments(k, u):
                yield tuple(u)

        yield from extend(8,budget)


if __name__ == '__main__':
    excluded, unresolved = [], []
    for size in range(2,129,2):
        (excluded if next(spectra(size),None) is None else unresolved).append(size)
    print(f'Proved for {len(excluded)} positive even sizes:', *excluded)
    print(f'Relaxation survives for {len(unresolved)} positive even sizes:', *unresolved)
