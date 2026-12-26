"""Diagnostics for the density bound. All imports are from the standard library."""

from collections import Counter, defaultdict
from itertools import product
from math import comb, exp, fsum, log, log1p, sqrt
from random import Random

EPS = 1e-8


def root(k):
    lo, hi = 0., 1.
    for _ in range(60):
        t = (lo+hi)/2
        if t**k < 1-t:
            lo = t
        else:
            hi = t
    return (lo+hi)/2


def f(a, b):
    if not a or not b:
        return 0.
    return a*log1p(b/a) + b*log1p(a/b)


def table(p, q, k, alpha):
    a = p.get(0, 0)
    b = [p.get(1 << j, 0) for j in range(k)]
    H = f(a, 1-a)
    B = fsum(f(a, v) for v in b)
    D = fsum(w*log(w/q[i]) for i, w in p.items() if w)
    assert D >= -EPS
    D = max(D, 0)
    assert sum((sqrt(p.get(i, 0))-sqrt(v))**2 for i, v in q.items()) <= D+EPS
    if k == 2:
        assert B <= 2*alpha*(H+sqrt(8*D*H))+EPS
    if 0 < a < 1:
        z = q[0]/a
        t, I = -log(a), D/a
        delta = sum(log1p(r/a) for r in b) - t
        assert -log(z)-1+z <= I+EPS
        assert delta <= I + 3*k*sqrt(I)+EPS
        def g(u):
            return f(1, exp(u)-1)
        gp = -exp(t/k)*log1p(-exp(-t/k))
        assert g(t/k) <= alpha*g(t)+EPS
        assert B <= a*(k*g(t/k)+gp*(I+3*k*sqrt(I)))+EPS
    return H, B, D


def independent(xs):
    q = {0: 1.}
    for j, x in enumerate(xs):
        q = {i + (b << j): w*r for i, w in q.items()
             for b, r in enumerate((x, 1-x))}
    return q


def random_tables():
    rng = Random(122626)
    count = 0
    for k in range(2, 9):
        alpha = root(k)**(k-1)
        q = independent([root(k)]*k)
        H, B, _ = table(q, q, k, alpha)
        assert abs(B-k*alpha*H) < EPS
        for _ in range(1000):
            q = independent([rng.uniform(.001, .999) for _ in range(k)])
            v = [rng.randrange(0, 25) for _ in q]
            if sum(v) == 0:
                v[0] = 1
            t = rng.choice([0., 1e-4, .5, 1.])
            p = {i: t*w/sum(v)+(1-t)*q[i] for i, w in enumerate(v)}
            table(p, q, k, alpha)
            count += 1
    print("Random or perturbed tables", count, "and equality tables", 7)


def union(xs):
    v = 0
    for x in xs:
        v |= x
    return v


def forecasts(family, n):
    result = {}
    for i in range(n):
        bit = 1 << i
        before = Counter(x & (bit-1) for x in family)
        after = Counter(x & (2*bit-1) for x in family)
        for y, count in before.items():
            result[i, y] = after[y] / count
    return result


def verify_tuples(family, n, k, alpha):
    m = len(family)
    L = log(m)
    v = forecasts(family, n)
    data = []
    for xs in product(family, repeat=k):
        R = 0.
        for i in range(n):
            bit = 1 << i
            for j, x in enumerate(xs):
                if not any(y & bit for h, y in enumerate(xs) if h != j):
                    prob = v[i, x & (bit-1)]
                    R -= log(1-prob if x & bit else prob)
        data.append((xs, union(xs), R))
    p = max(sum((x >> i) & 1 for x in family)/m for i in range(n))
    assert fsum(r for _, _, r in data)/len(data)+EPS >= k*(1-p)**(k-1)*L
    freq = Counter(z for _, z, _ in data)
    for target in (set(family), {z for z, _ in freq.most_common(m)}):
        kept = [(xs, r) for xs, z, r in data if z in target]
        s = len(kept)/len(data)
        ell = -log(s)
        H = B = D = 0.
        for i in range(n):
            bit = 1 << i
            states = defaultdict(Counter)
            for xs, _ in kept:
                hist = tuple(x & (bit-1) for x in xs)
                states[hist][sum((x >> i & 1) << j for j, x in enumerate(xs))] += 1
            for hist, hist_count in states.items():
                count = sum(hist_count.values())
                prob = {x: w/count for x, w in hist_count.items()}
                q = independent([v[i, y] for y in hist])
                h, b, d = table(prob, q, k, alpha)
                H += count*h / len(kept)
                B += count*b / len(kept)
                D += count*d / len(kept)
        cond = fsum(r for _, r in kept)/len(kept)
        assert H <= L+EPS and abs(D-ell) < EPS
        assert B-EPS <= cond <= B+k*ell+EPS
        assert s*cond+(1-s)*k*L+EPS >= k*(1-p)**(k-1)*L
        if k == 2:
            assert p+EPS >= s*(1-alpha-alpha*sqrt(8*ell/L)-ell/L)


def exhaustive(n, k):
    count = 0
    alpha = root(k)**(k-1)
    for mask in range(1 << (1 << n)):
        if mask.bit_count() < 2:
            continue
        family = [i for i in range(1 << n) if mask >> i & 1]
        verify_tuples(family, n, k, alpha)
        count += 2
    print("Conditional chain checks on", n, "points with k =", k, "targets", count)


def pairs(n):
    q = root(2)
    count = 0
    for mask in range(1 << (1 << n)):
        if mask.bit_count() < 2:
            continue
        family = [i for i in range(1 << n) if mask >> i & 1]
        m = len(family)
        p = max(sum((x >> i) & 1 for x in family)/m for i in range(n))
        freq = Counter(x | y for x, y in product(family, repeat=2))
        for success in (sum(freq[x] for x in family), sum(v for _, v in freq.most_common(m))):
            t = log(m*m/success)/log(m)
            assert p+EPS >= success/(m*m)*(1-q-q*sqrt(8*t)-t)
            count += 1
    print("Explicit pair checks on", n, "points, targets", count)


def layers(n, w, cut):
    # All pair counts are exact. Layer with layer uses the intersection size.
    # Pairs involving the upper tail always succeed.
    layer = comb(n, w)
    m = layer + sum(comb(n, u) for u in range(cut, n+1))
    degree = comb(n-1, w-1) + sum(comb(n-1, u-1) for u in range(cut, n+1))
    positive = 1 + sum(comb(w, j)*comb(n-w, w-j) for j in range(2*w-cut+1))
    total = m*m-layer*(layer-positive)
    assert 0 < total < m*m
    if n <= 10:
        fam = [x for x in range(1 << n) if x.bit_count() == w or x.bit_count() >= cut]
        assert len(fam) == m and sum(x & 1 for x in fam) == degree
        assert sum(x | y in set(fam) for x, y in product(fam, repeat=2)) == total
    print("Layer and tail", n, w, cut, "failure = %.5e" % ((m*m-total)/(m*m)),
          "p = %.8f" % (degree/m))


if __name__ == "__main__":
    random_tables()
    for k in (2, 3, 4):
        exhaustive(3, k)
    pairs(4)
    layers(8, 3, 5)
    layers(512, 204, 317)
    for n in (1000, 1728, 4096):
        shift = round(n**(1/3))**2
        w = int((1-root(2))*n)+shift+1
        cut = int(root(2)*n)+1
        assert w < cut
        layers(n, w, cut)
