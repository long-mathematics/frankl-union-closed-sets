"""Rational checks and exhaustive small examples. Python 3.10+."""
from fractions import Fraction as Q
from itertools import combinations

if not __debug__:
    raise RuntimeError("Enable assertions")


def constants():
    c = Q(199, 300)
    z = 1/c-Q(3, 2)
    beta = c/(1+2*z)
    s = beta*(Q(1, 2)-z)
    r = 1-c-s
    assert 0 < z < Q(1, 2)
    assert beta < c < Q(2, 3)
    gap = beta+2*(1-beta)/(1+2*z)-Q(1, 2)-Q(5, 6)
    assert gap > 0
    assert (1-c)/2 < 2*s/3
    assert 0 < r and s+3*r < 1
    assert (s/3+r)**2 > r
    print("c, z, beta0, s0, r =", c, z, beta, s, r)
    print("Influence margin =", gap)
    print("Coloring margin =", (s/3+r)**2-r)


def subsets(x):
    start = x
    yield x
    while x:
        x = (x-1) & start
        yield x


def check(n):
    N = 1 << n
    bits = [1 << j for j in range(n)]
    cube = range(N)
    full = (1 << N)-1
    up = [sum(1 << y for y in cube if y & x == x) for x in cube]
    down = [sum(1 << y for y in subsets(x)) for x in cube]
    weight = [x.bit_count() for x in cube]
    count = ideals = colors = influenced = 0
    for G in range(1, full+1):
        rows = [x for x in cube if G >> x & 1]
        if not all(G >> (x | y) & 1 for x, y in combinations(rows, 2)):
            continue
        count += 1
        a = len(rows)
        # Greedy interval map, checking maximal native containment directly.
        image = {}
        shifts = {}
        colors_at_start = {}
        covered = 0
        for x in rows:
            y = x
            for i in bits:
                if not y & i and G & down[y | i] & ~down[x] == 0:
                    if y == x:
                        colors_at_start[x] = i
                    y |= i
            interval = up[x] & down[y]
            assert not covered & interval
            covered |= interval
            image[x] = 1 << y
            shifts[x] = weight[y]-weight[x]
        U = sum(image.values())
        assert U.bit_count() == a
        D = full ^ U
        B = full ^ G
        holes = {}
        for i in bits:
            holes[i] = sum(1 << x for x in cube if not x & i and
                           not (G & down[x | i] & up[i]))
            assert not holes[i] & U
            assert holes[i].bit_count() <= N//2 - (up[i] & G).bit_count()
            assert all(not down[x] & ~holes[i] for x in cube if holes[i] >> x & 1)
        assert all(holes[i] >> x & 1 for x, i in colors_at_start.items())
        assert sum((holes[i] & G).bit_count() for i in bits) <= N-a
        for group in cube:
            left = right = 0
            for i in bits:
                if group & i:
                    left |= holes[i]
                else:
                    right |= holes[i]
            shared = left & right
            l = sum(bool(i & group) for i in colors_at_start.values())
            r = len(colors_at_start)-l
            u, v = (shared & B).bit_count(), (shared & G).bit_count()
            assert max(u, v) <= N-a-l-r
            assert min(left.bit_count(), right.bit_count()) >= min(l, r)+u
            assert left.bit_count()+right.bit_count() >= l+r+2*u+v
            assert N*(u+v) >= left.bit_count()*right.bit_count()
            colors += 1
        for H in subsets(G):
            if not H or any(G & up[x] & ~H for x in rows if H >> x & 1):
                continue
            ideals += 1
            h = H.bit_count()
            V = hull = d = s = w = 0
            for x in rows:
                if H >> x & 1:
                    V |= image[x]
                    hull |= up[x]
                    d += shifts[x]
                    s += shifts[x] > 0
                    w += weight[x]
            assert V == U & hull and V.bit_count() == h
            assert (2*d+h-s)*a <= a*hull.bit_count() <= h*N
            assert d <= hull.bit_count()-h
            inf = [2*(V & up[i]).bit_count()-h for i in bits]  # scale N/2
            assert 2*sum(inf) == 4*(w+d)-2*n*h
            assert N*sum(inf)+2*sum(t*t for t in inf) >= 4*h*(N-h)
            for i in bits:
                assert (G & up[i]).bit_count() <= h-s+N-2*(V & up[i]).bit_count()
            if 2*w < n*h:
                influenced += 1
                assert 3*h < 2*N and 3*a < 2*N
                assert any(2*(G & down[N-1-i]).bit_count() > a for i in bits) or 300*a < 199*N
    print(n, "points,", count, "families,", ideals, "nonempty upper subsets,",
          colors, "colorings,", influenced, "below-half subset means")


if __name__ == "__main__":
    constants()
    check(4)
