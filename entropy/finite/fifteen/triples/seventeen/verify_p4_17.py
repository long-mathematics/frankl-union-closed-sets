"""Additional local certificates and exterior rank lemma for a 17-point ground.

Run with python3 -IB verify_p4_17.py. The 16-point local checks are included.
The general sharp P4 frequency bound and local FC counts are separate premises.
"""

import json
from functools import cache
from itertools import combinations, product
from math import comb
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without -O or -OO.")

T = (7, 28, 112, 448)  # 123, 345, 567, 789
W = (164, 164, 328, 244, 389, 244, 328, 164, 164)
G = {0}
for t in T:
    G |= {x | t for x in G}
assert 511 in G and sum(W) == 2189
D = [sum(w for i, w in enumerate(W) if x >> i & 1) - 1093 for x in range(512)]
pc = int.bit_count


def check(node, kind, slope, target, yes=0, no=0):
    """Prove 2D(H) - slope * |H| >= target on each indicated nonempty fiber."""
    if type(node) is list:
        i, left, right = node
        assert type(i) is int and 0 <= i < 9 and not ((yes | no) >> i & 1)
        return (check(left, kind, slope, target, yes | (1 << i), no)
                + check(right, kind, slope, target, yes, no | (1 << i)))
    den = node["den"]
    assert type(den) is int and den > 0
    must = {511} | {x | g for x in range(1, 512) if x & yes == x for g in G}
    ban = {1 << i for i in range(9) if no >> i & 1}
    if kind == "base":
        # All triples meeting these nine points are precisely the four edges.
        must |= G
        ban |= {x for x in range(1, 512) if pc(x) <= 3 and x not in T}
    elif kind != "clip":
        ban.add(0)
        if kind == "low":
            ban |= {1 << i for i in range(9)}
    assert not must & ban
    val = [den * (2*d - slope) for d in D]
    for mult, z, b, X in node["rows"]:
        assert type(mult) is int and mult > 0 and X and len(set(X)) == len(X)
        assert all(type(x) is int and 0 <= x < 512 for x in [z, b] + X)
        # Any source forces z. Any two distinct sources force b.
        for i, x in enumerate(X):
            assert any(x | g == z for g in must | G)
            assert all(x | y == b for y in X[:i])
            val[x] += mult
        val[z] -= mult
        val[b] -= mult * (len(X)-1)
    lower = sum(val[x] for x in must)
    lower += sum(min(0, val[x]) for x in set(range(512)) - must - ban)
    assert lower >= den * target, (kind, yes, no, lower, den, target)
    print(kind, "yes/no masks", yes, no, "lower", lower, "/", den, flush=True)
    return len(node["rows"])


def high_shapes(n):
    """All possible rows of size at least six in a violating threshold family."""
    top = (1 << n) - 1
    if n == 7:
        # 2 n3 + n4 <= 15. A violation of deficit <= 10 forces n6 <= 2.
        for e in range(3):
            yield {top} | {top ^ (1 << i) for i in range(e)}
        return
    assert n == 8
    # 2 n3 + n4 <= 19. Failure of deficit <= 8 forces n6 + 2 n7 <= 7.
    # Complementary pairs form a graph. Mark the m points whose complements
    # are present. Two incident edges force their shared point to be marked.
    # Hence unmarked vertices have degree at most one. List edges between
    # marks, unmarked leaves at each mark, and the remaining matching.
    for m in range(4):
        facets = {top ^ (1 << i) for i in range(m)}
        edges = [(1 << i) | (1 << j) for i, j in combinations(range(m), 2)]
        for mask in range(1 << len(edges)):
            core = {top ^ e for k, e in enumerate(edges) if mask >> k & 1}
            for leaves in product(range(8 - 2*m), repeat=m):
                if sum(leaves) + len(core) + 2*m > 7:
                    continue
                u = m
                H = facets | core | {top}
                for i, degree in enumerate(leaves):
                    for _ in range(degree):
                        H.add(top ^ (1 << i) ^ (1 << u))
                        u += 1
                while len(H) - 1 + m <= 7:
                    yield H.copy()
                    if u + 1 >= 8:
                        break
                    H.add(top ^ (3 << u))
                    u += 2


def check_shape(n, H):
    """Check 2 n3 + n4 is small enough, ignoring rows of weight zero."""
    bound = (10 if n == 7 else 8) + sum(pc(x) - 5 for x in H)

    def compatible(x, y):
        return pc(x | y) < 6 or x | y in H

    candidates = [x for x in range(1 << n)
                  if pc(x) in (3, 4) and all(compatible(x, h) for h in H)]
    neighbors = {x: sum(1 << y for y in candidates if compatible(x, y))
                 for x in candidates}
    fours = sum(1 << x for x in candidates if pc(x) == 4)
    triples = sum(1 << x for x in candidates if pc(x) == 3)

    def restrictions(rows, caps):
        # Each entry records the selected rows contained in one subground.
        limits = []
        for y in range(1 << n):
            if pc(y) in caps:
                covered = sum(1 << x for x in candidates if x & y == x) & rows
                cap = caps[pc(y)]
                if pc(covered) > cap:
                    limits.append((covered, cap))
        return limits

    tc = restrictions(triples, {4: 2, 5: 2, 6: 3, 7: 3, 8: 4})
    fc = restrictions(fours, {5: 4, 6: 6, 7: 9, 8: 11})

    # These candidates already meet the local thresholds. When including
    # one more, it suffices to test those restrictions that involve it.
    def affected(conditions):
        return {1 << x: [(q, cap) for q, cap in conditions if q >> x & 1]
                for x in candidates}

    affected_t = affected(tc)
    affected_f = affected(fc)

    @cache
    def can_choose(chosen, pool, count):
        if count == 0:
            return True
        while pc(pool) >= count:
            bit = pool & -pool
            pool ^= bit
            if pc(chosen) < 2 or all(pc(chosen & q) < cap for q, cap in affected_t[bit]):
                adj = neighbors[bit.bit_length()-1]
                if can_choose(chosen | bit, pool & adj, count-1):
                    return True
        return False

    def visit(chosen, pool, possible_triples):
        needed = (bound - pc(chosen)) // 2 + 1
        assert needed > 0
        if needed <= n//2:
            assert not can_choose(0, possible_triples, needed), (n, H, chosen)
        while pool and pc(chosen) + pc(pool) + 2*min(pc(possible_triples), n//2) > bound:
            bit = pool & -pool
            pool ^= bit
            if pc(chosen) < 4 or all(pc(chosen & q) < cap for q, cap in affected_f[bit]):
                adj = neighbors[bit.bit_length()-1]
                visit(chosen | bit, pool & adj, possible_triples & adj)

    visit(0, fours, triples)
    can_choose.cache_clear()


def main():
    data = json.loads(Path(__file__).with_name("p4_17.json").read_text())
    targets = {"base": (24, 8024), "low": (18, 1102), "impure": (6, -16),
               "four": (3, 571), "high": (-6, 2170), "clip": (6, -2220)}
    rows = sum(check(data[label], label, *target) for label, target in targets.items())
    # At most 7 exterior points. Use 2D + 6(k-4)w at rank k.
    for pure in range(4):
        assert 8024 - 6*512*pure - 16*(comb(7, 3)-pure) > -2189
    # Exactly 8 exterior points. Use 2D + 3(k-5)w.
    for n in (7, 8):
        shapes = list(high_shapes(n))
        assert len(shapes) == {7: 3, 8: 60}[n]
        for H in shapes:
            check_shape(n, H)
        print("Threshold family support", n, "high-rank lists", len(shapes), flush=True)
    # On <= 6 points, 2 n3 + n4 <= 12 and a 6-point top pays one.
    # For smaller supports, 2 n3 + n4 <= 8.
    gaps = [8024 - 16*comb(8, 3) - 3*370*c + 2170*h + 2189
            for c, h in [(8, 0), (10, 1), (11, 2)]]
    assert min(gaps) > 0
    print("PASS", rows, "rows, minimum contradiction gap", min(gaps))


if __name__ == "__main__":
    main()
