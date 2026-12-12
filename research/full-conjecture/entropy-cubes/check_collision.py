"""Exact checks for collision.md. Python 3.10 or later, standard library."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import comb, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def log_interval(x):
    """Enclose ln(x) with rational endpoints."""
    x = F(x)
    assert x > 0
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < F(2)**k:
        k -= 1
    y = x / 2**k if k >= 0 else x * 2**(-k)
    assert 1 <= y < 2

    def small(y):
        z = (y-1)/(y+1)
        lo = 2 * sum(z**j/j for j in range(1, 43, 2))
        return lo, lo + 2*z**43/(43*(1-z*z))

    a, b = small(y)
    c, d = small(F(2))
    return a+min(k*c, k*d), b+max(k*c, k*d)


def down(x):
    return F((x*10**10)//1, 10**10)


def lower(x):
    return down(log_interval(x)[0])


# Scalar kernel bound from adaptive.md, with the smaller constant.
kappa = F(263, 1000)
assert 2*log_interval(2)[1] < F(1387, 1000)
coef = [F(1, j*(2*j-1)) for j in range(1, 7)]
coef.append(F(1387, 1000)-sum(coef))
assert min(coef) > 0
for j in range(1000):
    a, b = F(j, 1000), F(j+1, 1000)
    assert b*(1-a)*sum(c*b**(2*i) for i, c in enumerate(coef)) < kappa
print("Entropy error coefficient < 263/1000 on 1000 intervals")

c = [F(i, 1000) for i in (2859, 2596, 2236, 1824, 1358, 799, 1)]
assert log_interval(c[0])[1] < F(106, 100)
assert log_interval(c[0]/c[-1])[1] < 8


def bound_rank(i, j):
    return max(0, min(i, j) - int(abs(i-j) <= 1))


def charge(i, j):
    return (kappa*(i+j-2)+c[i]+c[j]-2)/2 - lower(c[bound_rank(i, j)])


worst = max(charge(i, j) for i in range(7) for j in range(7))
assert worst < F(546, 1000)
print("49 rank pairs, maximum charge <", int(worst*10**6)+1, "/ 10^6")
m0 = 2**80
bad = sum(comb(6000, j) for j in range(7))
assert 10000*bad < m0
assert 10**10*(3+2*2**40) < m0
assert worst + F(1, 1000) + kappa*F(1, 10000) + F(8, 10**10) < F(548, 1000)
print("Encoding exceptions <", "1/10000, rank exceptions < 1/10^10")
print("Total upper bound < 548/1000")

L0 = F(55451, 1000)
assert L0 < 80*lower(2)
rates = [F(i, 1000) for i in
         (0, 345, 401, 438, 465, 487, 505, 521, 535,
          548, 560, 570, 580, 589, 598, 606)]
assert rates == sorted(rates)
least = 1
for i in range(1, 16):
    v = F(i, 16)
    t = rates[i]
    rho = F(1)
    for depth in range(5):
        extra = F(12, 5) if depth == 4 else 0
        factor = L0+t-F(206, 100)+2*lower(v*rho)-extra
        assert factor > 0
        nxt = down((rho*factor - 2*t)/(2*L0))
        assert 0 < 2*nxt < rho
        rho = nxt
    least = min(least, rho)
assert least > F(1, 10**7)
total = sum(t*(2*i+1) for i, t in enumerate(rates))/256
assert total > F(550, 1000)
print("15 stopping rates, minimum final remainder > 1/10^7")
print("Integrated lower bound", total, "> 550/1000")


@cache
def exp_split(n, k):
    return F(n**n, k**k * (n-k)**(n-k))


def entropy_product(buckets):
    # Exponential of the sum of the bit entropies times the sample size.
    return prod(exp_split(n, k) for n, k in buckets.values())


def inspect(rows, width):
    # r counts strict steps to the largest row. Ties are resolved by the mask.
    rank = {}
    for x in reversed(rows):
        rank[x] = max((rank[y]+1 for y in rank if (x | y) == y), default=0)
    n = len(rows)
    heavy = Counter()
    codes = set()
    label = {}
    for x in rows:
        trace = []
        for i in range(width):
            b = 1 << i
            if x & b:
                continue
            if any(y & b and (x ^ y) & (b-1) == 0 for y in rows):
                heavy[i] += 1
                trace.append(i)
        assert len(trace) <= rank[x]
        codes.add(tuple(trace))
        # Use a partition combining a rank and a point.
        label[x] = (rank[x], x & 1)
    assert len(codes) == n
    assert sum(heavy.values()) <= sum(rank.values())
    seen = set()
    raw, split, sizes = {}, {}, Counter()
    incident = 0
    for x in rows:
        for y in rows:
            z = x | y
            if x != y and abs(rank[x]-rank[y]) == 1 and z in (x, y):
                incident += 1
            elif x != y:
                assert rank[z] <= bound_rank(rank[x], rank[y])
            key = label[x] if label[x] == label[y] else None
            sizes[key] += 1
            for i in range(width):
                b = 1 << i
                h = (i, x & (b-1), y & (b-1))
                for table, group in ((raw, h), (split, (key, h))):
                    count = table.setdefault(group, [0, 0])
                    count[0] += 1
                    count[1] += int(bool(z & b))
        above = [y for y in rows if rank[y] == rank[x]-1 and (x | y) == y]
        for edge in combinations(above, 2):
            assert edge not in seen
            seen.add(edge)
    assert max(0, incident-2*n)**2 <= 4*n**3
    N = n*n
    lab = F(N**N, prod(t**t for t in sizes.values()))
    assert entropy_product(raw) <= lab*entropy_product(split)
    return n*n


count = pairs = 0
for mask in range(1, 1 << 15):
    rows = [i+1 for i in range(15) if mask >> i & 1]
    family = set(rows)
    if all((x | y) in family for x, y in combinations(rows, 2)):
        count += 1
        pairs += inspect(rows, 4)
print("All nonempty union-closed families of nonempty subsets of [4]:", count)
print("Ordered pairs for the rank, coding and collision checks:", pairs)
