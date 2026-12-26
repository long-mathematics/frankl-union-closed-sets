"""Check explicit two-bit couplings on a rational grid, with exact entropy signs."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions.")


@lru_cache(None)
def factor(n):
    c = Counter()
    d = 2
    while n > 1:
        while not n % d:
            n //= d
            c[d] += 1
        d += 1
        if d*d > n > 1:
            c[n] += 1
            break
    return tuple(c.items())


# Represent a linear combination of entropies as rational multiples of log primes.
def linear(*terms):
    z = defaultdict(Q)
    for a, e in terms:
        for p, b in e:
            z[p] += a*b
    return tuple((p, v) for p, v in z.items() if v)


@lru_cache(None)
def H(x):
    return linear(*[(c, factor(c.denominator)) for c in x if c],
                  *[(-c, factor(c.numerator)) for c in x if c])


@lru_cache(None)
def lower(p, precision):
    return (p**precision).bit_length()-1


def nonnegative(e):
    if not e:
        return "equal"
    for k in (128, 1024, 8192, 65536):
        a = sum(c*(lower(p, k)+(c < 0)) for p, c in e)
        if a > 0:
            return "strict"
    raise AssertionError(("no positive lower bound", e))


def bit(i, x):
    return int(bool(x & i))


def p(x, i):
    return sum((v for j, v in enumerate(x) if j & i), Q(0))


def nest(a, b):
    """Aligned bits with probabilities of membership a,b."""
    for r, s, v in [(0, 0, 1-max(a, b)), (0, 1, b-a),
                    (1, 0, a-b), (1, 1, min(a, b))]:
        if v > 0:
            yield r, s, v


def mass(x, i, r):
    return p(x, i) if r else 1-p(x, i)


def conditional(x, i, r):
    j = 3-i
    return x[i*r+j]/mass(x, i, r)


@lru_cache(None)
def kind(x):
    s = {i for i, v in enumerate(x) if v}
    if len(s) == 1:
        return "constant"
    if s in ({0, 1}, {0, 2}):
        return "axis"
    if s == {0, 3}:
        return "diagonal"
    if len(s) == 3 and 0 in s:
        return "chain"
    assert s in ({1, 3}, {2, 3}, {1, 2, 3}, {0, 1, 2, 3})
    return "up"


@lru_cache(None)
def order(x):
    if kind(x) == "chain":
        return 1 if x[1] else 2
    if kind(x) == "axis":
        return 1 if x[1] else 2
    return 1 if p(x, 1) <= p(x, 2) else 2


@lru_cache(None)
def weight(x, i):
    if kind(x) == "diagonal":
        return linear((Q(1, 2), H(x)))
    r = p(x, order(x))
    h = H((r, 1-r))
    return h if i == order(x) else linear((1, H(x)), (-1, h))


def common(x, y, i):
    j = 3-i
    for r, s, w in nest(p(x, i), p(y, i)):
        for a, b, v in nest(conditional(x, i, r), conditional(y, i, s)):
            yield i*r+j*a, i*s+j*b, w*v


def independent(x, y):
    for i, j in product(range(4), repeat=2):
        if x[i] and y[j]:
            yield i, j, x[i]*y[j]


def diagonal(x, y):
    for r, s, w in nest(x[3], y[3]):
        for i, t in enumerate(x):
            if int(i == 3) == r and t:
                yield i, 3*s, w*t/(x[3] if r else 1-x[3])


def crossed(x, y, i):
    # X chain starts with i. Sample Y_j, couple X_i,Y_i and then fill X_j.
    j = 3-i
    for s in (0, 1):
        w = mass(y, j, s)
        if not w:
            continue
        for r, b, v in nest(p(x, i), conditional(y, j, s)):
            a = conditional(x, i, r)/p(y, j) if s else Q(0)
            assert 0 <= a <= 1
            yield i*r, i*b+j*s, w*v*(1-a)
            yield i*r+j, i*b+j*s, w*v*a


def anchor(x, y, i):
    # Preserve X_i in the union, then choose X_j conditionally given X_i,Y_j.
    j = 3-i
    for r in (0, 1):
        if mass(x, i, r) == 0:
            continue
        pieces = defaultdict(Q)
        for t, s, w in nest(p(x, i), p(y, i)):
            if r == t:
                for b in (0, 1):
                    pieces[s*i+b*j] += w*y[s*i+b*j]/mass(y, i, s)
        assert sum(pieces.values()) == mass(x, i, r)
        v = sum(w for b, w in pieces.items() if b & j)/mass(x, i, r)
        for a, b, t in nest(conditional(x, i, r), v):
            for row, w in pieces.items():
                if bit(j, row) == b:
                    yield r*i+a*j, row, w*t/(v if b else 1-v)


def flip(z):
    return ((b, a, w) for a, b, w in z)


def select(x, y):
    a, b = kind(x), kind(y)
    if "constant" in (a, b):
        return "constant", independent(x, y)
    if a == "axis":
        return "axis", common(x, y, 3-order(x))
    if b == "axis":
        return "axis", common(x, y, 3-order(y))
    if b == "diagonal":
        return "diagonal", diagonal(x, y)
    if a == "diagonal":
        return "diagonal", flip(diagonal(y, x))
    if a == "up" and b == "chain":
        key, z = select(y, x)
        return key, flip(z)
    i, j = order(x), order(y)
    if i == j or a == "up":
        return "common", common(x, y, i)
    if b == "chain" and p(x, i) > p(y, j):
        return "opposite chains", flip(crossed(y, x, j))
    if p(y, j) >= conditional(x, i, 1):
        return ("opposite chains" if b == "chain" else "crossed"), crossed(x, y, i)
    assert b == "up"
    u, w = 1-p(x, i), 1-p(y, i)
    if u <= w:
        alpha = y[0]/w
        return ("first, r<m" if alpha*u+1-conditional(x, i, 1)
                > 1-p(y, j)+u*(1-conditional(x, i, 1)) else "first, r>=m"), anchor(x, y, i)
    return ("second, l>=beta" if 1-p(x, j)-w >= y[i]
            else "second, l<beta"), flip(anchor(y, x, i))


def check(x, y):
    name, z = select(x, y)
    row, col, union = [[Q(0)]*4 for _ in range(3)]
    for i, j, w in z:
        assert w >= 0
        row[i] += w
        col[j] += w
        union[i | j] += w
    assert tuple(row) == x and tuple(col) == y, (name, x, y, row, col)
    excess = linear((1, H(tuple(union))),
                    *((p(a, i)-1, weight(b, i))
                      for a, b in ((x, y), (y, x)) for i in (1, 2)))
    return name, nonnegative(excess)


def laws(n):
    for a, b, c in product(range(n+1), repeat=3):
        d = n-a-b-c
        if d < 0:
            continue
        w = (a, b, c, d)
        if all(not w[j] or w[i | j] >= w[i] for i, j in product(range(4), repeat=2)):
            yield tuple(Q(v, n) for v in w)


if __name__ == "__main__":
    assert 3**12 > 2**19
    xs = list(laws(18))
    counts = Counter(check(x, y) for x, y in product(xs, repeat=2))
    print("Admissible laws on grid of denominator 18", len(xs))
    print("Ordered pairs", sum(counts.values()))
    for key in sorted(set(k for k, _ in counts)):
        print(key, "equal", counts[key, "equal"], "strict", counts[key, "strict"])
