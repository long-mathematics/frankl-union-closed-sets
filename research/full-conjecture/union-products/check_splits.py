"""Exact comparisons for splits.md. Python 3.10+, standard library."""
from functools import cache
from itertools import combinations
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Enable assertions")


def family(n):
    for mask in range(1, 1 << (1 << n)):
        yield frozenset(x for x in range(1 << n) if mask >> x & 1)


def closed(A):
    return all((x | y) in A for x, y in combinations(A, 2))


def join(A, B):
    return frozenset(x | y for x in A for y in B)


def parts(A, i):
    return tuple(frozenset(x for x in A if int(bool(i & x)) == s) for s in (0, 1))


@cache
def tests(a, b, num, den=1):
    # alpha = num/den. Here log(t) = (a+b)*h.
    # alpha*h <= p means num*log(t) <= b*den.
    # alpha*r <= h means num*a <= den*log(t).
    t = Fraction((a+b)**(a+b), a**a * b**b)
    # Rational bounds for natural logs by binary reduction.
    d = t.numerator.bit_length()-t.denominator.bit_length()
    d -= int(t < 2**d)

    def series(z):
        y = (z-1)/(z+1)
        low = sum(2*y**j/j for j in range(1, 51, 2))
        return low, low+2*y**51/(51*(1-y*y))

    e1, e2 = series(Fraction(2))
    y1, y2 = series(t/2**d)
    lo, hi = d*e1+y1, d*e2+y2
    assert hi*num <= b*den or lo*num > b*den
    assert lo*den >= a*num or hi*den < a*num
    return hi*num <= b*den, lo*den >= a*num


def residual(A, i, B):
    X, Y = parts(A, i)
    a, b, m, n = len(X), len(Y), len(A), len(B)
    c = sum(not (i & x) for x in B)
    u, v = join(X, B), join(Y, B)
    # exp(m*n*D) divided by exp(m*n*q*h)
    return (len(u | v)**(m*n)*(a**a*b**b)**c -
            len(u)**(a*n)*len(v)**(b*n)*m**(m*c))


def density(A, width):
    return sum(any(a & x == a for a in A) for x in range(1 << width))


def check_small():
    n = 3
    families = list(family(n))
    up = {A: density(A, n) for A in families}
    arbitrary = refined = 0
    for A in families:
        for B in families:
            assert len(join(A, B))*(1 << n) >= up[A]*len(B)
            arbitrary += 1
        for i in (1, 2, 4):
            X, Y = parts(A, i)
            a, b = len(X), len(Y)
            if not a or not b:
                continue
            k = min(map(int.bit_count, X))
            basic = all(tests(a, b, a << k))
            tight = all(tests(a, b, a << n, up[X]))
            assert not basic or tight
            if tight:
                for B in families:
                    assert residual(A, i, B) >= 0
                    refined += 1
    print("All three-point products:", arbitrary)
    print("Universal split tests on three points:", refined)
    # A zero layer with no common point. One layer adds all seven free bits.
    X = {2,4,6}
    Y = {7 | (x << 3) for x in range(128)}
    A = X | Y
    assert closed(A) and density(X, 10) == 768
    assert not all(tests(3,128,6)) and all(tests(3,128,4))
    partners = list(family(3))
    assert all(residual(A, 1, B) >= 0 for B in partners)
    print("Extra ten-point density example, partners on first three points:", len(partners))
    for a,b in enumerate((2,12,31,79,271,888), start=1):
        assert all(tests(a,b,a)) and not all(tests(a,b-1,a))
    print("Thresholds at k=0 through a = 6 passed")


def chain(length, start=0):
    return frozenset(((1 << j)-1) << start for j in range(length))


def witness(a, b, k, first, n):
    # Split flag is bit 0. Coordinates 1,...,b-1 carry the prefix chain.
    assert b >= a
    K = ((1 << k)-1) << b
    copies = [x << b for x in range(1 << k)]
    A = {x | K for x in chain(a, 1)} | {x | K | 1 for x in chain(b, 1)}
    if first:
        T = chain(n, b+k)
        extra = max(chain(b, 1)) ^ max(chain(a, 1))
        top = max(chain(b, 1)) | max(T)
        B = {top | y for y in copies} | {1 | K | t | extra for t in T} | {1 | K | top}
        expected = (1+a*n, a*n, 1+a*n)
    else:
        S, T = chain(n*n, b+k), chain(n, b+k+n*n)
        B = {s | max(T) | x | y for s in S for x in chain(a, 1) for y in copies}
        B |= {1 | K | max(S) | t for t in T}
        B |= {1 | K | max(S) | max(T) | x for x in chain(a, 1)}
        expected = (a*(n*n+n), b*(n*n+n-1), a*n*n+b*(n*n+n-1))
    if first:
        assert len(B) == (1 << k) + n + int(a > 1)
    else:
        assert len(B) == (1 << k)*a*n*n + n+a-1
    X, Y = parts(A, 1)
    U, V = join(X, B), join(Y, B)
    assert (len(U), len(V), len(U | V)) == expected
    assert closed(A) and closed(B)
    return residual(A, 1, B) < 0


def sharp():
    for a, b, k, first in [(1, 1, 0, True), (2, 6, 0, True),
                           (3, 24, 0, True), (1, 4, 1, True),
                           (5, 102, 0, False), (1, 40, 3, False)]:
        flags = tests(a, b, a << k)
        assert flags == (not first, first)
        n = next(n for n in (2, 4, 8, 16, 32, 64, 128) if witness(a, b, k, first, n))
        print("Negative split (a,b,k), failed test, tag length:", (a,b,k),
              1 if first else 2, n)
    for a in range(2, 15):
        for b in range(1, a):
            A = set(chain(a, 1)) | {x | 1 for x in sorted(chain(a, 1))[-b:]}
            assert closed(A) and residual(A, 1, A) < 0
    print("All 91 reversed-size witnesses through a = 14")


def stable():
    fs = [A for A in family(3) if closed(A)]
    pairs = 0
    for A in fs:
        if 0 not in A:
            continue
        for B in fs:
            if join(A, B) != B:
                continue
            for i in (1,2,4):
                X, Y = parts(A, i)
                if not Y:
                    continue
                assert join(X, B) == B and join(Y, B) <= parts(B, i)[1]
                assert join(X, Y) == Y and join(X, X) == X and join(Y, Y) == Y
                pairs += 1
    print("Stable-layer identities on three points:", pairs)


if __name__ == "__main__":
    check_small()
    sharp()
    stable()
