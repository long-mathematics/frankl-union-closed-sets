"""Small exact tests of support-rank.md and the restriction constructions."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")


def partitions(mask):
    if not mask:
        yield ()
        return
    bit = mask & -mask
    for row in partitions(mask ^ bit):
        yield row + (bit,)
        for j, x in enumerate(row):
            yield row[:j] + (x | bit,) + row[j+1:]


def families(n):
    for v in range(1, 1 << (1 << n)):
        A = {i for i in range(1 << n) if v >> i & 1}
        if len(A) >= 2 and all(x | y in A for x in A for y in A):
            yield A


@cache
def dimension(b, masks):
    # Echelon form of augmented incidence vectors, over the rationals.
    pivots = {}
    for x in masks:
        row = [1]+[(x >> j) & 1 for j in range(b)]
        for i in range(b+1):
            if not row[i]:
                continue
            if i not in pivots:
                pivots[i] = row
                break
            v = pivots[i]
            row = [v[i]*y - row[i]*z for y, z in zip(row, v)]
    return len(pivots)-1


def rank_cases(n):
    cases = 0
    patterns = [(len(P), [sum(1 << j for j, B in enumerate(P) if X & B)
                           for X in range(1 << n)])
                for P in partitions((1 << n)-1)]
    for F in families(n):
        m = len(F)
        for b, supports in patterns:
            sizes = Counter(supports[x] for x in F)
            r = dimension(b, tuple(sorted(sizes)))
            peak = max(sum(v for s, v in sizes.items() if s >> i & 1)
                       for i in range(b))
            p = 1
            for v in sizes.values():
                p *= v**v
            # Multiply (1) by (r+1)*m^2 before exponentiating.
            assert p**(2*(m-peak)*(r+1)) <= m**(r*m*m)
            if peak*2 <= m:
                assert m <= 2**(r*(r+1))
            cases += 1
    return cases


def join(A, B):
    return {x | y for x in A for y in B}


def construction(b, labels, widths):
    # Block i has marker i and one optional group for each label using i.
    masks = [1 << i for i in range(b)]
    index = b
    holes = {}
    for s in labels:
        for i in range(b):
            if s >> i & 1:
                n = widths[s, i]
                h = ((1 << n)-1) << index
                holes[s, i] = h
                masks[i] |= h
                index += n

    def allowed(s):
        return sum(x for i, x in enumerate(masks) if s >> i & 1)

    def sector(s):
        h = sum(holes.get((s, i), 0) for i in range(b))
        t = h
        A = set()
        while True:
            A.add(allowed(s) ^ t)
            if not t:
                break
            t = (t-1) & h
        return A

    base = [sector(s) for s in labels]
    F = set()
    for subset in range(1 << len(labels)):
        active = [j for j in range(len(labels)) if subset >> j & 1]
        A = {0}
        for j in active:
            A = join(A, base[j])
        private = 0
        for i in range(b):
            users = [labels[j] for j in active if labels[j] >> i & 1]
            if len(users) == 1:
                private += widths[users[0], i]
        assert len(A) == 1 << private
        F.update(A)
    assert join(F, F) == F
    return index, F, allowed


def profile_cases():
    # All binary widths for labels on two blocks.
    labels = [1, 2, 3]
    entries = [(s, i) for s in labels for i in range(2) if s >> i & 1]
    count = 0
    for values in product(range(2), repeat=len(entries)):
        _, F, allowed = construction(2, labels, dict(zip(entries, values)))
        for s in labels:
            actual = sum(not x & ~allowed(s) for x in F)
            assert actual >= 1 << sum(v for (t, i), v in zip(entries, values) if t == s)
        count += 1
    return count


def packing():
    index, F, allowed = construction(3, [3, 5, 6],
                                   {(s, i): 3 for s in [3, 5, 6] for i in range(3)})
    sizes = [sum(not x & ~allowed(s) for x in F) for s in [3, 5, 6]]
    assert index == 21 and len(F) == 383 and sizes == [65]*3
    assert len(F)**2 < sizes[0]**3
    assert all(2*sum(bool(x & (1 << i)) for x in F) > len(F) for i in range(3))
    print("Packing obstruction, points", index, "members", len(F), "sizes", sizes)
    cases = 0
    for t in range(1, 11):
        for a in range(1, t+1):
            blocks = [set(s) for s in combinations(range(t), a)]
            for h in range(1 << t):
                chosen = {i for i in range(t) if h >> i & 1}
                k = len(chosen)
                if not k:
                    continue
                n = sum(len(chosen & b) == 1 for b in blocks)
                assert n == k*comb(t-k, a-1)
                assert n*comb(t-1, k-1) == k*comb(t-a, k-1)*comb(t-1, a-1)
                cases += 1
    return cases


if __name__ == "__main__":
    for n in range(1, 5):
        print("Points", n, "rank cases", rank_cases(n))
    print("Binary width profiles", profile_cases())
    print("Incidence counts", packing())
    print("PASS")
