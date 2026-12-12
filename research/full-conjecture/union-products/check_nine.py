"""Integer checks for nine-blocks.md. Python 3.10+, no solver."""
from collections import Counter
from itertools import combinations, product
from math import comb, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def subsets(n, k):
    return [sum(1 << i for i in s) for s in combinations(range(n), k)]


def classes():
    # Pairwise-union multiplicities in a class with one partial block.
    counts = Counter(a | b for a, b in combinations(subsets(8, 3), 2))
    assert all(counts[s] == {4: 6, 5: 15, 6: 10}[s.bit_count()]
               for s in range(256) if 4 <= s.bit_count() <= 6)
    for q in range(57):
        assert 6*(9-q)+comb(q, 2) > 0
    # An absent six-set in the support family.
    four = subsets(6, 4)
    maximum = 0
    for v in range(1 << len(four)):
        if v.bit_count() <= maximum:
            continue
        chosen = [s for i, s in enumerate(four) if v >> i & 1]
        if all(x | y != 63 for x, y in combinations(chosen, 2)):
            maximum = len(chosen)
    assert maximum == 5
    for q in range(127):
        assert 72-q+3*max(0, q-42) > 0
    # Two partial blocks, including all graphs for the tight case r = 4.
    pairs = subsets(4, 2)
    for v in range(64):
        B = {15}
        for i, edge in enumerate(pairs):
            if v >> i & 1:
                B.update({x | edge for x in B} | {edge})
        assert sum(2*x.bit_count()-5 for x in B) >= 1
    counts = Counter(a | b for a, b in combinations(subsets(7, 2), 2))
    assert max(counts.values()) == 3
    assert all(3*(5-q)+comb(q, 2) >= 9 for q in range(22))
    assert all(3-q+comb(q, 2) >= 2 for q in range(7))
    # Fix P. Count all possible S, allowing every set of three exterior
    # full blocks, with the extra intersection condition for r = 4.
    for p, r, score in [(2, 4, 1), (2, 7, 3), (3, 6, 2), (4, 5, 2)]:
        C = (1 << r)-1
        count = sum((C & ~y).bit_count() >= 3 and
                    (p != 2 or r != 4 or bool(C & y))
                    for y in subsets(9-p, 4-p))
        assert count*(1 if p == 2 else 4) <= 12*score
        print("partial", p, "r", r, "possible charges", count, "score", score)


def projections():
    # All possible small sums in the numerical three-alphabet bound.
    minima = []
    for s in range(3, 12):
        minima.append(min(12*(s-2)-(12-s)*a*b*(s-a-b)
                          for a in range(1, s) for b in range(1, s-a)))
    assert minima == [3, 8, 8, 0, 0, 0, 3, 24, 60]

    # Generate downsets in products with 0 denoting a full coordinate.
    def downsets(dims):
        cells = list(product(*(range(d) for d in dims)))

        def visit(j, A):
            if j == len(cells):
                if A:
                    yield A
                return
            x = cells[j]
            yield from visit(j+1, A)
            if all(x[:i]+(0,)+x[i+1:] in A for i, a in enumerate(x) if a):
                yield from visit(j+1, A | {x})
        yield from visit(0, set())

    count = 0
    for dims in [(2, 2, 2), (2, 2, 3), (2, 3, 3), (3, 3, 3)]:
        for A in downsets(dims):
            count += 1
            large = sum(sum(v > 0 for v in x) >= 2 for x in A)
            assert large*prod(dims) <= len(A)*(prod(dims)-sum(dims)+2)
            assert 12*large <= len(A)*sum(dims)
    print("three-alphabet downsets", count)

    # All nonempty collections of rows with at least three partial values
    # for these four alphabet sizes. Check both projection bounds.
    count = 0
    for dims in [(2, 2, 2, 2), (2, 2, 2, 3), (2, 2, 2, 4)]:
        rows = [x for x in product(*(range(d) for d in dims))
                if sum(v > 0 for v in x) >= 3]
        closures = [set(product(*({0, v} for v in x))) for x in rows]
        for mask in range(1, 1 << len(rows)):
            count += 1
            A = set().union(*(K for j, K in enumerate(closures) if mask >> j & 1))
            I = [i for i in range(4) if all(x[i] for j, x in enumerate(rows)
                                           if mask >> j & 1)]
            B = [len({x[:i]+x[i+1:] for x in A}) for i in range(4)]
            for i in I:
                c = sum(len({(x[i], x[l]) for x in A}) for l in range(4) if l != i)
                assert B[i]*(c-5) >= 12*mask.bit_count()
            for i, j in combinations(I, 2):
                assert B[i]*B[j] >= 4*mask.bit_count()
    print("four-coordinate collections", count)


def join(x, y):
    return tuple(a if b == 0 or a == b else b if a == 0 else 1
                 for a, b in zip(x, y))


def synthetic(vary, sectors, exterior=3):
    # Each coordinate is empty (0), full (1) or misses a single point.
    # A partial symbol >= 2 stands for its own group of interchangeable
    # points. One independent choice of the missing point per partial
    # symbol. Joining two distinct choices fills the block.
    groups = [{x+(0,)*5 for x in product(*([1, 2] if j in vary else [1]
                                            for j in range(4)))}]
    sizes = {}
    for idx, (support, f, g, c) in enumerate(sectors, 3):
        for i in support:
            sizes[i, idx] = f-1
        assert sizes.get((4, c+2), g) == g
        sizes[4, c+2] = g
        groups.append({x+(v,)+(1,)*(exterior-1)+(0,)*(5-exterior)
                       for x in product(*([1, idx] if j in support else [0]
                                          for j in range(4)))
                       for v in [1, 2+c]})
    groups.extend({(1,)*i+(0,)+(1,)*(8-i)} for i in range(9))
    F = {(0,)*9}
    for group in groups:
        assert all(join(x, y) in group for x in group for y in group)
        F.update({join(x, y) for x in F for y in group})
    assert all(join(x, y) in F for x in F for y in F)
    assert all(x[:i]+(1,)+x[i+1:] in F for x in F
               for i in range(9) if x[i] > 1)
    return F, sizes


def example(vary, sectors, expected_case):
    F, sizes = synthetic(vary, sectors)

    def weight(x):
        return prod(sizes.get((i, a), 1) for i, a in enumerate(x))

    def supp(x):
        return frozenset(i for i, a in enumerate(x) if a)

    def part(x):
        return frozenset(i for i, a in enumerate(x) if a > 1)

    def pattern(x):
        return tuple(a if a > 1 else 0 for a in x)

    m = sum(map(weight, F))
    S = frozenset(range(4))
    G = {supp(x) for x in F if any(x)}
    assert all(len(R) >= 4 for R in G)
    assert all(2*sum(weight(x) for x in F if x[i]) < m for i in S)
    assert any(2*sum(weight(x) for x in F if x[i]) >= m for i in range(4, 9))

    D = [x for x in F if supp(x) == S and len(part(x)) >= 3
         and all(part(x) & R for R in G)]
    d = sum(map(weight, D))
    assert d
    A = {x for y in D for x in product(*({a, 1} if a else {a} for a in y))}
    assert A <= F
    B = [sum(map(weight, {x[:i]+(1,)+x[i+1:] for x in A})) for i in S]
    h = [sum(sizes.get((i, a), 1)
             for a in {x[i] for x in F if supp(x) & S == {i} and x[i] > 1})
         for i in S]
    case = 1 if any(h[i] >= 2*B[i] for i in S) else 2
    assert case == expected_case
    if case == 2:
        assert sum(h[i] >= B[i] for i in S) >= 2

    classes = {pattern(x) for x in F if part(x) <= S and len(part(x)) >= 2
               and len(supp(x)-S) >= 3}
    W = sum(weight(x)*(1 if len(part(x)) == 2 else 4) for x in classes)
    assert W >= 12*d
    for i in S:
        if h[i] < 2*B[i]:
            continue
        J = S-{i}
        pats = {pattern(x[:4]) for x in F if not x[i]}
        H = sum(weight(x) for x in pats if len(part(x)) == 1)
        Q = sum(weight(x) for x in pats if len(part(x)) >= 2)
        c = sum(sum(map(weight, {tuple(a if k in (i, l) else 0
                                       for k, a in enumerate(x)) for x in A}))
                for l in J)
        assert W >= h[i]*(H+4*Q)
        assert 2*(H+4*Q) >= c-5 and B[i]*(c-5) >= 12*d
    print("case", case, "symbolic rows", len(F), "rows", m, "removed", d,
          "weighted classes", W)


if __name__ == "__main__":
    classes()
    projections()
    scale = 100000
    one = [([0], 170, scale, 1)] + [
        (pair, 10, scale, j+2) for j, pair in enumerate(combinations((1, 2, 3), 2))]
    example(range(4), one, 1)
    example(range(3), one, 1)
    example(range(4), [([0], 15, 15*scale, 1), ([1], 15, 15*scale, 1),
                       ([2, 3], 60, scale, 2)], 2)
