"""Exact checks of the constructions. Requires Python 3.10 or later.

Large cases compute counts of disjoint components and numbers of points.
They do not enumerate the resulting families.
"""

from bisect import bisect_right
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import comb, isqrt


def require(test):
    if not test:
        raise ArithmeticError("comparison failed")


def log_bounds(x):
    """Natural log at rational x >= 1, by the positive atanh series."""
    require(x >= 1)
    t = (x - 1) / (x + 1)
    s = 2 * sum(t**i / i for i in range(1, 61, 2))
    return s, s + 2 * t**61 / (61 * (1 - t*t))


def dilution():
    # The first survivor and at least one other survivor suffice.
    tests = 0
    for i in range(20):
        d = F(i, 20)
        for s in range(2, 33):
            prob = 1 - d**s - s*(1-d)*d**(s-1)
            require(prob >= (1-d)*(1-d**(s-1)))
            require(d-d**s == d*(1-d**(s-1)))
            tests += 1
    for i in range(1, 100):
        v = F(i, 400)
        w = F(1, 2) - v
        for s in range(2, 33):
            require(2*(F(1, 2)**s-v**s) <= F(1, 2) < 2*w)
            tests += 1
    print("Dilution and two-bit drop tests", tests)
    p = F(17, 40)
    q = 1-p
    c = F(40168055558, 10**11)
    h_upper = p*log_bounds(1/p)[1] + q*log_bounds(1/q)[1]
    g_lower = p*q*log_bounds(q/p)[0]/h_upper
    z_upper = (p-c)/(p-c+c*g_lower)
    require(z_upper < F(348905, 10**6))
    print("Independent trace entropy fraction at 17/40 below 0.348905")


def products():
    # Input chain empty, a, ab. Over seven positions permute two plus
    # labels, four zero labels and one empty-only label. Keep each
    # different permutation once. Codes 0,1,2 are sets empty,a,ab.
    cells = []
    for i, j in combinations(range(7), 2):
        plus = (1 << i) | (1 << j)
        for k in range(7):
            if not plus >> k & 1:
                cells.append((plus, 1 << k))
    require(len(cells) == 105)

    def alphabet(mask, cell):
        plus, empty = cell
        if mask & plus:
            return (2,)
        if not mask & ~empty:
            return (0,)
        return (0, 1)

    products = {s: tuple(alphabet(s, cell) for cell in cells)
                for s in range(1, 128)}
    for s, a in products.items():
        for i in range(7):
            b = products[1 << i]
            c = products[s | (1 << i)]
            # Joining any singleton-indexed product verifies closure
            # under adjoining that factor. Iterate for arbitrary unions.
            for alpha, beta, gamma in zip(a, b, c):
                require({max(x, y) for x in alpha for y in beta} == set(gamma))

    different = set(products.values())
    # Distinct products are disjoint because the positions forced
    # to ab are different. Count each product just once.
    require(len({tuple(len(a) == 1 and a[0] == 2 for a in p)
                 for p in different}) == len(different))
    size = 0
    deg = [[0, 0] for _ in cells]
    for prod in different:
        num = 1 << sum(len(a) == 2 for a in prod)
        size += num
        for i, a in enumerate(prod):
            for j in (0, 1):
                deg[i][j] += num*sum(x > j for x in a)//len(a)
    require(all(d == deg[0] for d in deg))
    da, db = deg[0]
    require(3*da < 2*size and 3*db < size)
    print("Chain product blocks, distinct products, rows and degrees",
          len(cells), len(different), size, da, db)


def all_subsets(group):
    for k in range(1, len(group)+1):
        for x in combinations(group, k):
            yield frozenset(x)


def verify(sets, points, d):
    require(all(frozenset({i}) in sets for i in range(points)))
    require(all(0 < len(s) and max(s) < points and min(s) >= 0 for s in sets))
    counts = [0]*points
    for s in sets:
        for i in s:
            counts[i] += 1
    require(all(v == d for v in counts))
    above = [[] for _ in counts]
    for a in sets:
        for i in a:
            above[i].append(a)
    for group in above:
        for a, b in combinations(group, 2):
            require(a & b in sets)


def core(h, u):
    """Explicit horizontal downset, then the vertical correction."""
    sets = set()
    d = 0
    for a in all_subsets(range(h)):
        if a in sets:
            continue
        orbit = {frozenset((i+j) % h for i in a) for j in range(h)}
        gain = sum(0 in b for b in orbit)
        if d+gain > u:
            break
        d += gain
        sets.update(orbit)
    degree = u-d
    require(0 <= degree < h)
    v = 2*h
    whole = {frozenset(i*h+j for j in a) for i in range(v) for a in sets}
    for i in range(v):
        for j in range(h):
            for k in range(1, degree//2+1):
                whole.add(frozenset({i*h+j, ((i+k) % v)*h+j}))
            if degree % 2:
                whole.add(frozenset({i*h+j, ((i+h) % v)*h+j}))
    return whole


def choices(s):
    v = s*(s-1)**2
    first, second = set(), set()
    for i in range(0, v, s):
        first.update(all_subsets(range(i, i+s)))
    a = s-1
    for i in range(0, v, a*a):
        second.add(frozenset(range(i, i+a*a)))
        for j in range(a):
            second.update(all_subsets(range(i+j*a, i+j*a+a)))
            second.update(all_subsets(range(i+j, i+a*a, a)))
    for sets in first, second:
        verify(sets, v, 2**(s-1))
    return len(first), len(second)


def prime_at_least(n):
    while any(n % d == 0 for d in range(2, isqrt(n)+1)):
        n += 1
    return n


@cache
def layers(h):
    require(prime_at_least(h) == h)
    degrees, counts = [0], [0]
    for k in range(1, h):
        require(comb(h, k) % h == 0)
        degrees.append(degrees[-1]+comb(h-1, k-1))
        counts.append(counts[-1]+comb(h, k))
    return degrees, counts


def core_size(h, u):
    # At prime h all nonempty proper orbits have size h.
    require(1 <= u < 2**(h-1))
    degrees, counts = layers(h)
    index = bisect_right(degrees, u)-1
    num, residual = divmod(u-degrees[index], index+1)
    require(num*h <= comb(h, index+1) and 0 <= residual < h)
    return 2*h*(counts[index]+h*num) + h*h*residual


def lengths(s):
    a = (s-1)**2*(2**s-1)
    b = s*(2*(s-1)*(2**(s-1)-1) - (s-1)**2+1)
    require(b-a == (s-1)*(2**s-s*s)+1)
    return a, b


def plan(n, t, length):
    # One may increase h. Use a prime for easy exact orbit counts.
    h = prime_at_least(2+t.bit_length())
    require(t >= 32 and length >= 2*t*h**6+4*n*t*h*h)
    R = 2*h*h
    least = points = width = 0
    switches = []
    for s in range(3, 1+t.bit_length()):
        v = s*(s-1)**2
        d = t-2**(s-1)+1
        first, second = lengths(s)
        size = v*core_size(h, d)+R*min(first, second)-v*R
        step = abs(first-second)
        require(step <= width+1 and size > 0)
        switches.append(step)
        least += size
        points += v*R
        width += step*R
    a = core_size(h, t)
    require(points <= 2*h**6 and least <= t*points)
    require(R*t <= h*a and a <= R*t <= width)
    count, residue = divmod(length-least, a)
    require(count >= 2*n)
    points += count*R
    total = least+count*a
    for step in reversed(switches):
        copies = min(R, residue//step)
        total += copies*step
        residue -= copies*step
    require(residue == 0 and total == length and points*t <= 2*t*h**6+h*length)
    return points


def examples():
    for h in (5, 6, 7):
        for u in range(1, 17):
            a = core(h, u)
            verify(a, 2*h*h, u)
            if h != 6 and u < 2**(h-1):
                require(core_size(h, u) == len(a))
    for s in range(3, 9):
        require(choices(s) == lengths(s))
    print("Verified 48 explicit regular collections and 12 alternative collections")
    # An explicit small extension. Use all singleton missing sets,
    # then three pair edges in each block, with different old blocks.
    old = [set(), set(range(3)), set(range(3, 6)), set(range(6))]
    missing = {frozenset(s) for i in (0, 3) for k in (1, 2)
               for s in combinations(range(i, i+3), k)}
    verify(missing, 6, 3)
    G = {frozenset(x) for x in old} | {frozenset(range(6))-s for s in missing}
    require(len(G) == 16 and all(x | y in G for x in G for y in G))
    require({sum(i in x for x in G) for i in range(6)} == {11})
    require(len({frozenset(x for x in G if i in x) for i in range(6)}) == 6)
    print("Explicit separating extension with 16 rows and common degree 11")


def big():
    # Powers of a single free bit, m=2, q=1/2, k=3, target r=3/4.
    # Use bit lengths in place of natural logs for both small corrections.
    checked = 0
    for a in (104, 128, 192):
        D = 1 << a
        T = D//(2**12 * D.bit_length()**6)
        for j in range(3):
            U = 1 << j
            for shift in (-23, 0, 37):
                N = 4*(U*D**3+shift)
                reserve = N//(2**32 * N.bit_length()**9)
                den = U*(D//2+T)
                B = isqrt((N//4-reserve)//den)
                require(11*D < 10*B < 19*D)
                n = 0
                for i in range(3):
                    c = 2 if i < j else 1
                    n += plan(a+(i < j), c*T, c*(B-D))
                P = U*B**3
                t = N//4-den*B**2
                final = plan(n, t, N-P)
                require(F(D//2+T, B)*P+t == N//4)
                require(final < N)
                checked += 1
    print("Exact large construction plans checked", checked)
    print("Last plan, rows, omitted rows per point and points", N, N//4, final)


if __name__ == "__main__":
    dilution()
    products()
    examples()
    big()
