"""Exact small-instance diagnostics and the fixed-height cutoff calculation."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def log_interval(x):
    """For x in [1, 5/2], use the atanh series with a geometric tail."""
    assert 1 <= x <= F(5, 2)
    z = F(x - 1, x + 1)
    lo = 2 * sum(z**k / k for k in range(1, 61, 2))
    return lo, lo + 2*z**61 / (61*(1-z*z))


l2, u2 = log_interval(2)
la, ua = log_interval(F(5, 2))
rho = F(2, 5)**4
gain = rho / (5*(2-rho))
assert gain == F(8, 3085)
assert 3163 < 12 + (2+4*la) / (gain*u2)
assert 12 + (2+4*ua) / (gain*l2) < 3164
print("Height 7 gain", gain, "cutoff exponent strictly between 3163 and 3164")


@cache
def split_entropy(n, a):
    # Exp of n times a binary entropy, including deterministic bits.
    return F(n**n, a**a * (n-a)**(n-a))


def classes(mass, bits, cap):
    left = set(mass)
    while left:
        rows = left.copy()
        v = sum(mass[x] for x in left)
        d = 0
        while d != cap:
            total = sum(mass[x] for x in rows)
            for i in bits:
                k = sum(mass[x] for x in rows if x & i)
                if 0 < 5*k <= 3*total:
                    rows = {x for x in rows if not x & i}
                    d += 1
                    break
            else:
                break
        w = sum(mass[x] for x in rows)
        assert w * 5**d >= v * 2**d
        left -= rows
        yield rows, w, d


def read(rows, mass, bits, r, d):
    """Group conditional probabilities by histories. Check (3) pathwise."""
    hist = []
    used = Counter()
    mask = 0
    for i in bits:
        size, zero = Counter(), Counter()
        for x in rows:
            size[x & mask] += mass[x]
            if not x & i:
                zero[x & mask] += mass[x]
        hist.append([(n, zero[z]) for z, n in size.items()])
        for x in rows:
            if not x & i and zero[x & mask] < size[x & mask]:
                used[x] += 1
        mask |= i
    assert all(used[x]+d <= r[x] for x in rows)
    ent = prod(split_entropy(n, a) for h in hist for n, a in h)
    w = sum(mass[x] for x in rows)
    assert ent == F(w**w, prod(mass[x]**mass[x] for x in rows))
    return hist, sum(mass[x]*used[x] for x in rows), ent


def pair(A, B, ha, hb, mass):
    # Return exp(G_ab * w_a * w_b) with unnormalized integer class masses.
    z = prod(split_entropy(n*m, u*v)
             for a, b in zip(ha, hb) for n, u in a for m, v in b)
    dist = Counter()
    for x in A:
        for y in B:
            dist[x | y] += mass[x]*mass[y]
    s = sum(dist.values())
    assert z <= F(s**s, prod(k**k for k in dist.values()))
    return z


def check(mass, bits, r, cap):
    total = sum(mass.values())
    parts = list(classes(mass, bits, cap))
    infos = [read(A, mass, bits, r, d) for A, w, d in parts]
    R = sum(used for _, used, _ in infos)
    ent = prod(e for _, _, e in infos)
    # Check the class-square bound, with b = actual maximum restriction count.
    rho = F(2, 5)**max(d for A, w, d in parts)
    assert sum(w*w for _, w, _ in parts) >= rho/(2-rho)*total**2
    G = F(1)
    for j, (A, w, d) in enumerate(parts):
        ha, _, e = infos[j]
        for k, (B, v, _) in enumerate(parts[:j+1]):
            z = pair(A, B, ha, infos[k][0], mass)
            G *= z if j == k else z*z
            if j != k:
                continue
            if d != cap:
                assert z**5 <= e**(4*w)
            else:
                patterns = {frozenset(x for x in A if not x & i) for i in bits
                            if 0 < 5*sum(bool(x & i) for x in A) <= 3*len(A)}
                assert all(len(u & v) <= 1 for u, v in combinations(patterns, 2))
                assert len(A) < 16 or len(patterns) <= 2
    # Eq. (4) after clearing denominators and exponentiating.
    s = min(sum(w for x, w in mass.items() if not x & i) for i in bits)
    # 2.718 < exp(1), for example by truncating its series after 1/6!.
    assert G * F(2718, 1000)**(s*R) >= ent**(2*s)
    return len(parts)*(len(parts)+1)//2


families = tests = pairs = 0
for n in range(1, 5):
    bits = [1 << i for i in range(n)]
    top = (1 << n)-1
    for mask in range(1 << top):
        family = {top} | {x for x in range(top) if mask >> x & 1}
        if any(x | y not in family for x, y in combinations(family, 2)):
            continue
        families += 1
        r = {}
        for x in sorted(family, reverse=True):
            r[x] = max((1+r[y] for y in r if x | y == y), default=0)
        for mass, order, limit in [
            ({x: 1 for x in family}, bits, None),
            ({x: 1+x.bit_count() for x in family}, bits[::-1], None),
            ({x: 1 for x in family if x}, bits,
             max(0, max(r[x] for x in family if x)-2)),
        ]:
            tests += 1
            pairs += check(mass, order, r, limit)

# Exercise the terminal estimate with N >= 16 and two distinct rare columns.
# The rows are complements of the edges of two disjoint 8-edge stars.
edges = [{i//8, i+2} for i in range(16)]
patterns = [{j for j, e in enumerate(edges) if i in e} for i in range(18)]
assert all(len(x & y) <= 1 for x, y in combinations(patterns, 2))
assert sum(5*len(p) >= 2*len(edges) for p in patterns) == 2
print("Closed families through four points", families)
print("Input and partition cases", tests)
print("Class pairs with repetition", pairs)
print("Terminal test with 16 rows and two low-frequency columns passed")
