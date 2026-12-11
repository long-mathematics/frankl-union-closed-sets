"""Diagnostics for the projection signatures, five-base order and joint deletion."""
from collections import Counter
from functools import reduce
from itertools import combinations
from operator import and_, or_


if not __debug__:
    raise RuntimeError("Enable assertions")


def below(x, y):
    return x | y == y


def closed(rows):
    return all(x | y in rows for x, y in combinations(rows, 2))


def fork(P, B, C, M):
    assert B | C == M and B != C
    L, N = sorted(P - {B, C, M})
    assert L != 0 and below(L, N) and below(N, B & C)
    for w in bits(N ^ L):
        assert {E for E in P if not E & w} == {L}
    return L, N


def bits(x):
    while x:
        b = x & -x
        yield b
        x -= b


def five_base_orders():
    # Label the four nontop bases 0,...,3. Deduplicate their column
    # patterns and ignore zero columns. The top contains all points.
    tested = systems = allowed = 0
    for mask in range(1 << 16):
        tested += 1
        rows = [sum(1 << j for j in range(16) if mask >> j & 1 and j >> k & 1)
                for k in range(4)]
        P = set(rows) | {mask}
        if len(P) != 5 or 0 in P or not closed(P):
            continue
        systems += 1
        # Test all possible sets of witness types. A forced incidence
        # in B_y obstructs a lower y-row omitting a second witness z.
        types = [k for k in range(4) if mask >> (1 << k) & 1]
        for t in range(1, len(types)+1):
            for group in combinations(types, t):
                def can_miss(y, z):
                    return y != z and all(below(rows[j], rows[y])
                                          for j in range(4) if j != z)
                if not all(any(can_miss(y, z) for z in group) for y in group):
                    continue
                allowed += 1
                assert t == len(types) == 2
                B, C = [rows[k] for k in group]
                L, N = fork(P, B, C, mask)
                assert all((B | X) in P and (C | X) in P for X in P)
                assert all(X | L == X for X in P)
    assert allowed
    print("Five bases, patterns tested / closed systems / surviving witness choices",
          tested, systems, allowed)


def signatures():
    systems = cases = paths = 0
    for n in range(1, 5):
        top = (1 << n)-1
        for mask in range(1 << top):
            family = {top} | {x for x in range(top) if mask >> x & 1}
            if not closed(family):
                continue
            systems += 1
            for i in bits(top):
                G = {x & ~i for x in family}
                Q = G & family
                P = {x for x in Q if x | i in family}
                if not P:
                    continue
                cases += 1
                M, I = reduce(or_, Q), reduce(and_, P)
                assert M in P
                seen = set()
                for x in Q:
                    S = frozenset(E for E in P if below(x, E))
                    assert M in S
                    assert (S, x & I) not in seen
                    seen.add((S, x & I))
                    for E in P:
                        assert x | E == reduce(and_, (b for b in S if below(E, b)))
                    if x not in P:
                        assert all(y in Q - P for y in G if below(y, x))
                for y in bits(M):
                    count = sum(bool(y & x) for x in Q)
                    j = sum(bool(y & x) for x in P)
                    assert count <= 1 << (I.bit_count()+j-1)
                    D = sorted((x for x in Q-P if x & y), key=int.bit_count)
                    for k in range(1, len(D)+1):
                        paths += 1
                        assert closed(G - set(D[:k]))
    print("Families through four points / nonempty directions / deletion prefixes",
          systems, cases, paths)


def delete_joint(G, E, y, z):
    Y = {A for A in G if A != E and below(A, E) and A & y}
    Z = {A for A in G if A != E and below(A, E) and A & z}
    assert not Y & Z and all(A | D == E for A in Y for D in Z)
    if len(Z) < len(Y):
        Y, Z = Z, Y
    s = len(Y)
    deleted = {E} | Y | set(sorted(Z, key=int.bit_count)[:s])
    assert len(deleted) == 2*s+1 and closed(G-deleted)
    for x in bits(E):
        assert sum(bool(A & x) for A in deleted) >= s+1
    return s


def joint_examples():
    # Put two independent hole systems below a common joint row.
    # Both always allow the empty hole. Add all five edges and a top.
    counts = Counter()
    small = []
    for word in range(1 << 7):
        rows = {0} | {x+1 for x in range(7) if word >> x & 1}
        if all(x & y in rows for x, y in combinations(rows, 2)):
            small.append(rows)
    i, y, z, c, missing = 1, 2, 4, 8, 16
    L = (127 << 4)
    N = L | c
    B, C = N | y, N | z
    M = B | C
    P = {L, N, B, C, M}
    E = M ^ missing
    for first in small:
        for second in small:
            lower = ({0, E} | P |
                     {(B ^ missing) ^ (x << 5) for x in first} |
                     {(C ^ missing) ^ (x << 8) for x in second})
            F = lower | {x | i for x in P}
            assert closed(F)
            G = {x & ~i for x in F}
            assert G == lower
            s = delete_joint(G, E, y, z)
            assert s == min(len(first), len(second))
            counts[s] += 1
    print("Synthetic joint deletions by smaller side", *sorted(counts.items()))


def five_positions():
    # Enumerate the private coordinate split and both incidence bounds.
    bounds = []
    for k in range(6):
        candidates = []
        for u in range(6-k):
            v = 5-k-u
            if not k and min(u, v) == 0:
                continue
            c = 2**u + 2**v
            candidates.append(c + min(8*k, (8*k + k*c)//2))
        bounds.append(max(candidates))
    assert bounds == [18, 25, 25, 24, 25, 27]
    print("One-sided rows for k=0 through 5", *bounds)
    assert 9 + 32 + max(bounds) + 6 < 76


if __name__ == "__main__":
    signatures()
    five_base_orders()
    joint_examples()
    five_positions()
