"""Exact finite checks of projection losses and the error from repeated draws."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def signed(rows, bit):
    return sum(1 if x & bit else -1 for x in rows)


def check(F, n):
    m = len(F)
    directions = [1 << j for j in range(n)]
    P = {i: {a for a in F if not a & i and a | i in F} for i in directions}
    sizes = {i: len(rows) for i, rows in P.items()}
    for a in F:
        seen = 0
        for t in range(1, n+1):
            for b in F:
                if a | b == b and (a ^ b).bit_count() == t:
                    seen |= a ^ b
            assert 2**seen.bit_count() <= m**t
            stats["radius"] += 1

    loss = {}
    for T in range(1 << n):
        removed = {a for a in F if any(a != b and a | b == b
                                       and (b ^ a) & ~T == 0 for b in F)}
        loss[T] = removed
        projected = {a & ~T for a in F}
        assert len(projected) == m - len(removed)
        for z in directions:
            if not z & T:
                assert -signed(projected, z) == -signed(F, z) + signed(removed, z)
        stats["projections"] += 1
        if T.bit_count() == 2:
            i, j = (d for d in directions if d & T)
            gaps = {a for a in F if not a & T and a | T in F
                    and a | i not in F and a | j not in F}
            common = P[i] & P[j]
            assert gaps.isdisjoint(P[i] | P[j])
            assert removed == P[i] | P[j] | gaps
            assert all(a | T in F for a in common)
            stats["squares"] += len(common)
            stats["gaps"] += len(gaps)

    # Count all ordered draws via multisets, including repeats.
    weights = {d: j+1 for j, d in enumerate(directions)}
    mass = sum(weights.values())
    for k in (2, 3):
        total = cost = 0
        for draws in combinations_with_replacement(directions, k):
            mult = len(set(permutations(draws))) * prod(weights[i] for i in draws)
            counts = Counter(a for i in draws for a in P[i])
            T = sum(set(draws))
            observed = sum(abs((a in loss[T])-counts[a]) for a in F)
            bound = sum(v*(v-1)//2 for v in counts.values()) + len(loss[T]-counts.keys())
            assert observed <= bound
            for z in directions:
                if z & T:
                    continue
                assert abs(signed(loss[T], z)-sum(signed(P[i], z) for i in draws)) <= observed
            total += mult
            cost += mult * observed
            stats["samples"] += len(set(permutations(draws)))
        assert total == mass**k
        # Exact expected error via per-row events, independently of the multiset loop.
        alternate = 0
        for a in F:
            single = sum(weights[i] for i in directions if a in P[i])
            # Inclusion-exclusion on the minimal upward differences.
            diffs = [a ^ b for b in F if a != b and a | b == b]
            gaps = [d for d in diffs if d.bit_count() <= k
                    and not any(e != d and d | e == d for e in diffs)]
            dropped = 0
            for length in range(1, len(gaps)+1):
                for group in combinations(gaps, length):
                    union = 0
                    for gap in group:
                        union |= gap
                    if union.bit_count() > k:
                        continue
                    subset = union
                    hits = 0
                    while True:
                        allowed = mass - sum(weights[d] for d in directions if d & subset)
                        hits += (-1)**subset.bit_count() * allowed**k
                        if not subset:
                            break
                        subset = (subset-1) & union
                    dropped += (-1)**(length-1)*hits
            # E|discarded - V| = E V + P(discarded) - 2 P(V>0).
            alternate += k*single*mass**(k-1) + dropped - 2*(mass**k-(mass-single)**k)
        assert alternate == cost

    if all(P.values()):
        I = {i: {j for j in directions if all(x & j for x in P[i])} for i in directions}
        J = {z: {i for i in directions if z not in I[i]} for z in directions}
        for z in directions:
            assert len(J[z] - I[z]) <= sizes[z]
            for i in (J[z] - I[z]) - {z}:
                assert P[z] & P[i]
        stats["interaction"] += 1
        degrees = {i: sum(bool(a & i) for a in F) for i in directions}
        misses = {i: {z for z in directions if not any(a & z for a in P[i])}
                  for i in directions}
        K = max(sizes.values())
        for z in directions:
            zeros = {i for i in directions if z in misses[i]}
            assert len(zeros) <= 1 + max(degrees.values()) - degrees[z]
            for i in zeros - {z}:
                assert all(a & i for a in F if a & z)
                assert degrees[i]-degrees[z] >= sizes[i]
        for w in (weights, degrees, dict.fromkeys(directions, 1)):
            W, v = sum(w.values()), max(w.values())
            t = {i: sum(w[z] for z in directions if z not in I[i]) for i in directions}
            e = {i: sum(w[z] for z in misses[i]) for i in directions}
            d = sum(w[z]*(max(degrees.values())-degrees[z]) for z in directions)
            assert sum(w[i]*(2*t[i]-W) for i in directions) <= K*v*W
            assert sum(w[i]*e[i] for i in directions) <= v*(W+d)
            for i in directions:
                b = sum(w[z]*signed(P[i], z) for z in directions)
                assert b >= W-(sizes[i]-1)*(2*t[i]-W)-2*e[i]
            stats["weighted"] += 1
        if min(sizes.values()) == max(sizes.values()) and len(set(map(len, J.values()))) == 1:
            r = sizes[directions[0]]
            if all(any(x & j for x in P[i]) for i in directions for j in directions if j != i):
                for z in directions:
                    assert sum(signed(P[i], z) for i in directions) >= n-r*(r-1)-2
                stats["balanced"] += 1


stats = Counter()
for n in range(1, 5):
    top = (1 << n)-1
    for mask in range(1 << top):
        family = {top} | {x for x in range(top) if mask >> x & 1}
        if any(a | b not in family for a, b in combinations(family, 2)):
            continue
        stats["families"] += 1
        check(family, n)
for key in sorted(stats):
    print(key, stats[key])

# Nonvacuous check of the x <= 1/2 regime. Blocks of two points are
# adjoined in a chain, giving only two-point covers. In two uniform
# draws, either both positions of one block occur or the error is zero.
n = 512
m = n//2 + 1
Lupper = (m-1).bit_length()
k = 2
assert 6*k*Lupper <= n
cost = sum(1 for i in range(n) for j in range(n) if i != j and i//2 == j//2)
assert cost == n
Llower = Lupper-1
assert cost <= 3*m*(3*k*Llower)**2
print("Two-point block chain, mean absolute error 1 /", n)
