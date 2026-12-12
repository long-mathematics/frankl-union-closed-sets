"""Integer checks for the binary affine construction. Python 3.10+."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod


def check(test):
    if not test:
        raise ArithmeticError("failed comparison")


def base(n):
    top = 2**n-1
    return (0,) + tuple(top ^ (1 << i) for i in range(n)) + (top,)


def factors(family):
    """Direct Möbius recursion and union fibres, only for small families."""
    result = {}
    for x in family:
        m = Counter(x | y for y in family)
        check(m.keys() <= family)
        mu = {}
        for y in sorted(m):
            mu[y] = int(x == y) - sum(v for z, v in mu.items() if z | y == y)
        result[x] = sum(Q(v*v, m[y]) for y, v in mu.items())
    return result


def dot(x, y):
    return (x & y).bit_count() % 2


def affine_counts(t, copies):
    """Group every nonempty subset of owners by its affine span."""
    flat_dimensions = {}
    for mask in range(1, 1 << t):
        i = (mask & -mask).bit_length()-1
        # All nonzero forms vanishing on the space of differences.
        forms = [a for a in range(1,t) if all(
            not dot(a, j ^ i) for j in range(t) if mask >> j & 1)]
        span = sum(1 << j for j in range(t) if all(
            not dot(a, j ^ i) for a in forms))
        check(mask & span == mask)
        h = span.bit_count()
        check(h*(len(forms)+1) == t)
        flat_dimensions[span] = h*len(forms)*copies
    return Counter(flat_dimensions.values())


def finite():
    n, t, copies = 30, 16, 2
    a = base(n)
    m = len(a)
    k = factors(set(a))
    check(k[0] == 872 and k[a[-1]] == Q(1,32))
    check(all(k[u] == Q(8,15) for u in a[1:-1]))
    delta = prod(k.values())
    check(delta**5 * 2**112 < 1)
    print("base determinant", delta)
    counts = affine_counts(t, copies)
    check(counts == {30:16, 28:120, 24:140, 16:30, 0:1})
    print("free blocks and number of affine subspaces", sorted(counts.items()))
    B = (t-1)*copies
    ground = n*t*B
    M = t*m**B
    R = 1 + sum(count*m**free for free, count in counts.items() if free != B)
    check(ground == 14400 and M == 2**154 and 128*R < M)
    check(M+R < 2**155)
    d_single = (t//2)*m**B + n*m**(B-1)
    check(2*d_single - M == 15*M//128)
    check(M+R < 2*d_single and 8*(2*d_single-M+R) < M)
    # At most this fraction of singleton rows has all blocking blocks full
    # for at least one specified rival owner.
    bad = Q(t-1, m**(copies*t//2))
    loss = (Q(14,100)-bad)*150*M - (2*ground+1)*155
    check(loss > 20*M and 20*8 > 155)
    print("finite comparison passed on", ground, "points, M = 2^154")


def toy():
    """Build the actual family at t=4, B=3, n=3, including all mixed rows."""
    t, n = 4, 3
    a = base(n)
    top = a[-1]
    k = factors(set(a))
    blocks = [(i, j) for i in range(t) for j in range(1,t)]
    def put(owner, form, value):
        return value << (n*blocks.index((owner, form)))
    singleton, good = {}, {}
    parts = []
    for i in range(t):
        fixed = sum(put(j, b, top) for j,b in blocks if dot(i ^ j,b))
        piece = set()
        for word in product(a, repeat=t-1):
            x = fixed | sum(put(i,b,v) for b,v in enumerate(word, start=1))
            check(x not in singleton and x != 0)
            piece.add(x)
            singleton[x] = prod(k[u] for u in word)
            if all(any(dot(b,i ^ j) and v != top
                       for b,v in enumerate(word, start=1))
                   for j in range(t) if j != i):
                good[x] = i
        parts.append(piece)
    # Accumulate unions, retaining all layer intersections in the audit.
    layers = {0:{0}}
    for i, piece in enumerate(parts):
        for mask, old in list(layers.items()):
            layers[mask | (1 << i)] = {x | y for x in old for y in piece}
    mixed = set().union(*(s for mask,s in layers.items() if mask.bit_count() > 1))
    check(mixed.isdisjoint(singleton))
    family = set(singleton) | mixed | {0}
    cols = {frozenset(x for x in family if x >> j & 1)
            for j in range(n*len(blocks))}
    check(len(cols) == n*len(blocks) and len(set(map(len,cols))) == 1)
    all_k = factors(family)
    for x in good:
        check(singleton[x]/2 <= all_k[x] <= singleton[x])
    upper = family - {0} - good.keys()
    check(all(x | y in upper for x in upper for y in family))
    check(prod(all_k[x] for x in upper) <= 1)
    print("toy family", len(family), "rows,", len(good),
          "good singleton rows,", len(upper), "upper rows")


if __name__ == "__main__":
    finite()
    toy()
    print("PASS")
