"""Exact arithmetic for local-exponents.md and local-values.md. Python 3.10+."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import lcm, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def subsets(items):
    items = tuple(items)
    for n in range(len(items)+1):
        yield from combinations(items, n)


def witnesses():
    for k in range(2, 6):
        singles = [{i: int(i > 0)} for i in range(k)]
        yield k, singles, [1]*k, Q(1, k), Q(k-1)
        if k >= 3:
            pair = {k-2: 1, k-1: 0}
            yield k, singles[:-2]+[pair], [1]*(k-1), Q(1, k-1), Q(k-2)
        if k >= 4:
            triangle = [dict.fromkeys(e, Q(1, 2)) for e in combinations(range(k-3, k), 2)]
            yield (k, singles[:-3]+triangle, [2]*(k-3)+[1]*3,
                   Q(2, 2*k-3), Q(k-3))
    star = [{0: 0}]+[{1: Q(7, 12), j: Q(5, 12)} for j in range(2, 5)]
    yield 5, star+[dict.fromkeys(range(2, 5), Q(1, 3))], [3, 1, 1, 1, 2], Q(3, 8), Q(5, 4)
    yield (5, [{0: 0}]+[dict.fromkeys(e, Q(1, 2)) for e in combinations(range(1, 4), 2)],
           [2, 1, 1, 1], Q(2, 5), Q(1))


def symbolic_unions(sizes, width):
    # 0 absent, 1 full, j+2 omits one of the points allocated to family j.
    weights = {}
    for chosen in subsets(range(len(sizes))):
        slots = []
        for i in range(width):
            js = [j for j in chosen if i in sizes[j]]
            if not js:
                slots.append([0])
            elif len(js) > 1 or sizes[js[0]][i] == 1:
                slots.append([1])
            else:
                slots.append([1, js[0]+2])
        for row in product(*slots):
            weights[row] = prod(sizes[j-2][i]-1 for i, j in enumerate(row) if j >= 2)
    # A join is deterministic except at two partially filled positions of
    # the same type. Those can stay partial or fill, depending on the holes.
    for x, y in combinations(weights, 2):
        z = tuple((u or v) if not u or not v or u == v else 1 for u, v in zip(x, y))
        assert z in weights
    for row in weights:
        for i, j in enumerate(row):
            if j > 1:
                assert row[:i]+(1,)+row[i+1:] in weights
    return weights


def construction(k, labels, units, cap, R):
    mu = [Q(x, sum(units)) for x in units]
    assert max(sum(p for p, U in zip(mu, labels) if i in U) for i in range(k)) == cap
    A = {i: int(i == 0) for i in range(k)}
    assert all(0 < len(U) < k and sum(U.values()) == int(0 not in U) for U in labels)
    all_labels = [A]+labels
    scores = []
    for chosen in subsets(all_labels):
        scores.append(sum(x for U in chosen for i, x in U.items()
                          if sum(i in V for V in chosen) == 1))
    assert max(scores) == R
    q = lcm(R.denominator, *(x.denominator for U in all_labels for x in U.values()))
    N, K, L = 3, 256, sum(units)*2**70
    t = N**q

    def choices(x):
        assert x >= 0 and (q*x).denominator == 1
        return N**int(q*x)

    sizes = [{i: choices(x) for i, x in U.items()} for U in all_labels]
    for d, p, U in zip(sizes[1:], mu, labels):
        d[min(U)] *= K
        d[k] = int(L*p)*choices(R-sum(U.values()))
        d.update(dict.fromkeys(range(k+1, 2*k-1), 1))
        assert prod(d.values()) == K*L*p*choices(R)
    weights = symbolic_unions(sizes, 2*k-1)
    m = sum(weights.values())
    assert all(sum(bool(j) for j in row) >= k or not any(row) for row in weights)
    assert sum(w for x, w in weights.items() if all(x[:k]) and not any(x[k:])) == t
    counts = [sum(w for x, w in weights.items() if x[i]) for i in range(2*k-1)]
    main = K*L*choices(R)
    bound = Q(1, K)+Q(2+2**len(all_labels)*K**k, K*L)
    assert 0 <= m-main <= bound*main and bound < Q(1, 128)
    assert max(counts[:k]) < (cap+Q(1, 128))*m
    assert min(counts[k:]) == m-t-1 and 2*min(counts[k:]) > m
    print(f"k={k} marginal={cap} exponent={R} collections={len(scores)} "
          f"symbolic_rows={len(weights)} t={t}")


def check_star():
    vertices = set(range(4))
    options = [set(U) for U in subsets(vertices) if U]
    cases = 0
    for family in subsets(options):
        if not family or any(x.isdisjoint(y) for x, y in combinations(family, 2)):
            continue
        if set.intersection(*family):
            continue
        if any(all(len(U.intersection(T)) >= 2 for U in family)
               for T in combinations(vertices, 3)):
            continue
        edges = [U for U in family if len(U) == 2]
        center = set.intersection(*edges)
        assert len(edges) == 3 and len(center) == 1 and vertices-center in family
        assert all(len(U)+len(U & center) >= 3 for U in family)
        cases += 1
    print(f"four-vertex subfamilies={2**len(options)} star cases={cases}")


def count_checks():
    # All union-closed families on four points, with 2 or 3 designated
    # blocks. The unused points form the exterior when nonempty.
    partitions = [(1, 2), (3, 4), (3, 12), (1, 2, 4), (3, 4, 8)]
    tests = caps = cases = 0
    for F in subsets(range(16)):
        if any(x | y not in F for x, y in combinations(F, 2)):
            continue
        for blocks in partitions:
            k, m = len(blocks), len(F)
            s = (1 << k)-1
            hits = [sum(1 << i for i, B in enumerate(blocks) if B & x) for x in F]
            t = sum(u == s and not x & ~sum(blocks) for x, u in zip(F, hits))
            if not t:
                continue
            cases += 1
            Z = hits.count(s)
            n = [sum(u & ~v == 0 for u in hits) for v in range(s+1)]
            for parts in subsets(range(1, s+1)):
                if not parts or any(x & y for x, y in combinations(parts, 2)):
                    continue
                h = len(parts)
                assert m*Z**h >= t**(h-1)*prod(n[u] for u in parts)
                tests += 1
            c = Q(max(sum(bool(u & (1 << i)) for u in hits) for i in range(k)), m)
            singles = sorted((n[1 << i] for i in range(k)), reverse=True)
            for r in range(1, k):
                assert ((k-r+1)*singles[r-1] >= (2-(k+r-1)*c)*m
                        +(k+r-3)*Z+(k-r-1)*n[0])
                if c <= Q(2, k+r-1):
                    assert m >= t**r*Q(k+r-3, k-r+1)**r*((1-r*c)*m/Z+r-1)
                    caps += 1
    print(f"family/partition cases={cases} disjoint products={tests} finite cap bounds={caps}")


if __name__ == "__main__":
    for witness in witnesses():
        construction(*witness)
    check_star()
    count_checks()
