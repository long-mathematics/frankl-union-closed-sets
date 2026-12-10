"""Integer certificate for Frankl via elimination of incident size profiles."""
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
from functools import lru_cache
from itertools import combinations_with_replacement, product

Q = 100000
seed = ((Q, 0), (Q // 2, Q // 2), (Q, Q))


def hull(points):
    pool = set(points)
    left, right = min(pool), max(pool)
    if left == right:
        return (left,)

    def above(a, b, points):
        x, y = a
        h, k = b[0] - x, b[1] - y

        def dist(p):
            return h * (p[1] - y) - k * (p[0] - x)

        pos = [p for p in points if dist(p) > 0]
        if not pos:
            return [a]
        m = max(pos, key=dist)
        return above(a, m, pos) + above(m, b, pos)

    return tuple(above(left, right, pool) + above(right, left, pool))


def enclosure(points):
    corners = set()
    for u, v, den in points:
        assert den > 0 and u >= 0 and 0 <= v <= Q * den
        x, y = u // den, v // den
        X, Y = -(-u // den), -(-v // den)
        corners.update(((x, y), (x, Y), (X, y), (X, Y)))
    return hull(corners)


@lru_cache(maxsize=4096)
def transform(polygons):
    z = polygons[0]
    for poly in polygons[1:]:
        z = enclosure((x*u, y*v, Q) for x, y in poly for u, v in z)
    return enclosure((Q*Q, (Q-y)*Q, x+Q-y) for x, y in z)


def maxima(poly):
    top = -1
    for x, y in sorted(poly, reverse=True):
        if y > top:
            yield x, y
            top = y


def estimate(pool, rounds=2):
    A = {k: seed for s in pool for k in s}
    for _ in range(rounds):
        B = {}
        for k in A:
            points = []
            for s in pool:
                if k in s:
                    t = list(s)
                    t.remove(k)
                    points.extend(transform(tuple(A[j] for j in t)))
            B[k] = transform((hull(points),) * (k-1))
        A = B
    out = {}
    for s in pool:
        # The occupation bound worsens in each coordinate.
        val = 1000000
        for (a, b), (c, d), (e, f) in product(*(maxima(A[k]) for k in s)):
            r, u = a*c*e, Q**3 - b*d*f
            assert u >= 0 and r > 0
            val = min(val, 1000000*u // (r+u))
        out[s] = val
    return out


def verify(K, target):
    pool = list(combinations_with_replacement(range(3, K+1), 3))
    while pool:
        bounds = estimate(pool)
        if K == 14 and max(bounds.values()) < target:
            bounds = estimate(pool, 3)
        eliminated = [s for s in pool if bounds[s] >= target]
        print(len(pool), max(bounds.values()), eliminated, flush=True)
        assert eliminated
        pool = [s for s in pool if s not in eliminated]


if __name__ == '__main__':
    verify(9, 500500)
    verify(14, 500001)
