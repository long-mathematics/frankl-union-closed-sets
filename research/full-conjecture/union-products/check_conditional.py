"""Integer tests for conditional.md. Python 3.10+, no third-party modules."""
from collections import Counter
from itertools import permutations
from math import comb, prod
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Enable assertions")


def representatives(n):
    # Distinct orbits are disjoint. Mark all labelled families in each orbit.
    maps = []
    for p in permutations(range(n)):
        maps.append([1 << sum(1 << p[i] for i in range(n) if x >> i & 1)
                     for x in range(1 << n)])
    found = set()
    rows = []

    def search(x, mask):
        if x < 0:
            if mask and mask not in found:
                orbit = {sum(t[y] for y in rows) for t in maps}
                assert not found.intersection(orbit)
                found.update(orbit)
                yield tuple(rows), len(orbit)
            return
        yield from search(x-1, mask)
        if all(mask >> (x | y) & 1 for y in rows):
            rows.append(x)
            yield from search(x-1, mask | 1 << x)
            rows.pop()

    yield from search((1 << n)-1, 0)
    assert len(found) == 2771103


def compare(terms):
    left = prod(x**v for x, v in terms.items() if v > 0)
    right = prod(x**(-v) for x, v in terms.items() if v < 0)
    return (left > right)-(left < right)


def tests(rows, n):
    # Values are linear combinations of logarithms scaled by m^2.
    m = len(rows)
    d = [sum(x >> i & 1 for x in rows) for i in range(n)]
    D = max(d)
    kernel = Counter({m: m*m})
    interval_bound = kernel.copy()
    for x in rows:
        for b in Counter(x | y for y in rows).values():
            kernel[b] -= b
        down = sum(x | y == x for y in rows)
        up = sum(x | y == y for y in rows)
        interval_bound[down] -= down
        if up > 1:
            s, t = divmod(m-down, up-1)
            assert s >= 1
            interval_bound[s] -= (up-1-t)*s
            interval_bound[s+1] -= t*(s+1)
    interval_bound.subtract(kernel)
    assert compare(interval_bound) >= 0
    prefix = Counter()
    S = 0
    prev = 1
    for i in sorted(range(n), key=d.__getitem__, reverse=True):
        S |= 1 << i
        count = len({x & S for x in rows})
        prefix[count] += d[i]*m
        prefix[prev] -= d[i]*m
        prev = count
    prefix.subtract(kernel)
    assert compare(prefix) >= 0

    # Keep one representative per distinct varying column.
    active = {tuple(x >> i & 1 for x in rows): i for i in range(n) if 0 < d[i] < m}
    ids = list(active.values())
    k = len(ids)
    assert (compare(prefix) == 0) == (m == 1 << k)
    if len(ids) < 2 or D == m:
        return False, compare(prefix) == 0
    r = min(Fraction(D-sum(x & S == S for x in rows), S.bit_count()-1)
            for S in range(1 << n) if S.bit_count() >= 2 and
            not S & ~sum(1 << i for i in ids))
    assert r >= 1
    a, b = r.numerator, r.denominator
    diff = Counter({x: b*v for x, v in kernel.items()})
    diff[m] -= b*(m-D)*m+a*(k-1)*m
    for i in ids:
        diff[d[i]] += a*d[i]
        diff[m-d[i]] += a*(m-d[i])
    assert compare(diff) >= 0
    if 2*D <= m:
        assert compare(prefix) == 0 and m == (1 << k)
    return True, compare(prefix) == 0


def stars(n):
    # Direct integer evaluation using the number i of leaves in Y.
    b = 1 << n
    m = b+1
    kernel = Counter({m: 2*m*m})
    for i in range(n+1):
        u = 1 << i
        kernel[u+1] -= 2*comb(n, i)*(u+1)
        kernel[u] -= 2*comb(n, i)*(b-u)
    optimal = Counter({m: b*m*(2-n), b//2+1: b*m*n})
    optimal.subtract(kernel)
    nested = Counter({m: b*m, 2: b*m})
    nested.subtract(kernel)
    assert compare(nested) > 0
    return compare(optimal)


def main():
    counts = Counter()
    for rows, weight in representatives(5):
        gap, equal = tests(rows, 5)
        counts['representatives'] += 1
        counts['labelled'] += weight
        if gap:
            counts['gap_checked'] += weight
        if equal:
            counts['nested_equality'] += weight
    for key, value in sorted(counts.items()):
        print(key, value)
    print('sign of optimized projection value minus conditional entropy')
    for n in range(1, 7):
        sign = stars(n)
        assert sign == (1 if n < 5 else -1)
        print('leaves', n, 'sign', sign)


if __name__ == '__main__':
    main()
