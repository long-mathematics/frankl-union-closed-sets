"""Rational constants and exact finite checks for adaptive.md. Python 3.10+."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def log_unit(x):
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    lo = 2 * sum(z**k/k for k in range(1, 61, 2))
    return lo, lo + 2*z**61/(61*(1-z*z))


l2, u2 = log_unit(F(2))
assert 2*u2 < F(1387, 1000)
assert 7*F(6, 5)/10 + F(9, 16) < F(6, 5)**2
assert 4/F(1+1+F(1, 2)+F(1, 6)+F(1, 24))**2 < F(9, 16)


def log_upper(x):
    assert x >= 1
    x = F(x)
    k = 0
    while x > 2:
        x /= 2
        k += 1
    return log_unit(x)[1] + k*u2


def label_bound(x):
    if x == 1:
        return F(0)
    return log_upper(1/x) + (1/x-1)*log_upper(1/(1-x))


kappa = F(33, 125)
coeff = [F(1, j*(2*j-1)) for j in range(1, 7)]
coeff.append(F(1387, 1000)-sum(coeff))
assert min(coeff) > 0
maximum = F(0)
for j in range(1000):
    a, b = F(j, 1000), F(j+1, 1000)
    bound = b*(1-a)*sum(c*b**(2*i) for i, c in enumerate(coeff))
    maximum = max(maximum, bound)
assert maximum < F(263, 1000) < kappa
print("Scalar bound on 1000 intervals < 263/1000 < 33/125")

rho = [F(i, 100000) for i in [100000, 49678, 23824, 10528, 3629, 0]]
B = F(4562, 1000)
A = 360*l2-F(12, 5)
for d, x in enumerate(rho[:-1]):
    y = rho[d+1]
    assert 0 <= 2*y < x
    cost = label_bound(x) + kappa*(1 if d == 4 else 6-d)
    margin = A*(x-2*y) - (B*(1-x)+cost)
    assert B >= cost and margin > F(1, 1000)
    print("depth", d, "cost <", (int(cost*10**6)+1), "/ 10^6, margin >=",
          int(margin*10**6), "/ 10^6")
assert 8000**2 < 2**360 * rho[4]
print("Height seven exponent 360, residual error < 1/2000")


@cache
def exp_entropy(n, k):
    # exp(n times the entropy of a binary split of sizes k,n-k).
    return F(n**n, k**k * (n-k)**(n-k))


def parts(family, bits, r):
    left = family.copy()
    while left:
        sub = left.copy()
        d = 0
        while d < len(r)-2:
            for i in bits:
                nxt = {x for x in sub if not x & i}
                if len(nxt) < len(sub) and len(nxt)*r[d] >= len(sub)*r[d+1]:
                    sub = nxt
                    d += 1
                    break
            else:
                break
        assert len(sub) >= r[d]*len(left)
        yield sub, d, len(left)
        left -= sub


def inspect(rows, d, bits, ranks, r):
    n = len(rows)
    mask = 0
    seen = set()
    hist = []
    spent = Counter()
    keep = []
    for i in bits:
        absent = frozenset(x for x in rows if not x & i)
        counts = Counter(x & mask for x in rows)
        holes = Counter(x & mask for x in absent)
        h = [(v, holes[z]) for z, v in counts.items()]
        hist.append(h)
        for x in absent:
            if holes[x & mask] < counts[x & mask]:
                spent[x] += 1
        if not (0 < len(absent) < n) or absent in seen:
            assert all(k in (0, m) for m, k in h)
        else:
            keep.append((absent, sum(k for m, k in h if k < m)))
            if d < len(r)-2:
                assert len(absent)*r[d] < n*r[d+1]
        seen.add(absent)
        mask |= i
    assert all(spent[x]+d <= ranks[x] for x in rows)
    assert prod(exp_entropy(m, k) for h in hist for m, k in h) == n**n
    if d == len(r)-2:
        for (a, _), (b, _) in combinations(keep, 2):
            assert len(a & b) <= 1
        for weights in ([1 for _ in keep], [s for _, s in keep]):
            s = sum(len(a)*w for (a, _), w in zip(keep, weights))
            assert s*s <= n*(max(weights, default=0)*s+sum(weights)**2)
        stats["terminal"] += 1
    else:
        stats["early"] += 1
    return hist


def defect(h, g):
    # Exact exp of the cross defect times the product of class sizes.
    return prod(exp_entropy(n, a)**b * exp_entropy(m, b)**a /
                exp_entropy(n*m, a*b) for n, a in h for m, b in g)


def check(family, bits, r):
    ranks = {}
    for x in sorted(family, reverse=True):
        ranks[x] = max((1+ranks[y] for y in ranks if x | y == y), default=0)
    assert max(ranks.values()) <= len(r)-2+2
    info = list(parts(family, bits, r))
    assert sum(len(s)*(2*v-len(s)) for s, _, v in info) == len(family)**2
    assert prod(exp_entropy(v, len(s)) for s, _, v in info) * prod(
        len(s)**len(s) for s, _, _ in info) == len(family)**len(family)
    reads = [inspect(s, d, bits, ranks, r) for s, d, _ in info]
    for j, (s, _, _) in enumerate(info):
        for t in range(len(bits)):
            h = reads[j][t]
            own = defect(h, h)
            assert own >= 1
            for k in range(j):
                g = reads[k][t]
                m = len(info[k][0])
                # Twice the cross expectation is bounded by the two diagonals.
                assert defect(h, g)**(2*m*len(s)) <= own**(m*m)*defect(g, g)**(len(s)**2)
                stats["cross"] += 1


stats = Counter()
for size in range(1, 5):
    bits = [1 << i for i in range(size)]
    top = (1 << size)-1
    for mask in range(1 << (top-1)):
        family = {top} | {x for x in range(1, top) if mask >> (x-1) & 1}
        if any(x | y not in family for x, y in combinations(family, 2)):
            continue
        stats["families"] += 1
        check(family, bits, rho)
        cap = max(0, size-3)
        short = [F(2**(cap+1-d)-1, 2**(cap+1)-1) for d in range(cap+2)]
        check(family, bits[::-1], short)
# A full cube exercises all four restrictions at the height-seven thresholds.
cube = set(range(64, 128))
bits = [1 << i for i in range(7)]
assert next(parts(cube, bits, rho))[1] == 4
check(cube, bits, rho)
check(set(range(1, 128)), bits, rho)
print("Families of nonempty rows through four points", stats["families"])
print("Additional tests with 64 and 127 nonempty rows on seven points")
print("Classes, early and terminal", stats["early"], stats["terminal"])
print("Off-diagonal entropy comparisons", stats["cross"])
