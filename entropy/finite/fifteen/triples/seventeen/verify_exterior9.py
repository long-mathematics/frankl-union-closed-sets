"""Bound 2a3+a4-a6-2a7-3a8-4a9 by 12 for a union-closed
subfamily of a counterexample supported on at most nine points.

Inputs to the argument are the classification of non-FC triple systems
and the bounds 6,9,11 for the number of four-sets on 6,7,8 points.
A family on 9 points has at most floor(9*11/5)=19 four-sets, by
counting their occurrences in eight-point subsets. All computations
use only the Python standard library. Run without -O.
"""
if not __debug__:
    raise SystemExit("Run with assertions enabled")

CAP = (0,0,0,0,1,5,6,9,11,19)


def union(items):
    v = 0
    for x in items:
        v |= x
    return v


def penalty(F, n):
    # Proper high members only. The full n-set is counted separately.
    return sum(x.bit_count()-5 for x in F if 6 <= x.bit_count() < n)


def closure(items):
    F = {0}
    for x in items:
        F |= {x | y for y in F}
    return F


def small():
    # On at most 6 points the crude caps alone suffice.
    for n in range(7):
        assert 2*(n//2) + CAP[n] <= 12
    # For 7 or 8 points it suffices to list the allowed systems of
    # three or four triples. The possible components are classified
    # separately. The names below use the same labels as that proof.
    examples = {
        "P3": (7,28,112),
        "D3": (7,11,52),
        "D2+P1": (7,11,112),
        "P2+P1": (7,28,224),
        "D4": (7,11,52,224),
        "D2+D2": (7,11,112,176)
    }
    for n in (7,8):
        assert 4 + CAP[n] - (n-5) <= 12  # at most two triples
        for name, T in examples.items():
            if union(T) >= 1 << n:
                continue
            F = closure(T)
            budget = 2*len(T) + CAP[n] - (n-5) - 13
            if penalty(F,n) > budget:
                continue
            # A violation would require no further high members.
            assert penalty(F,n) == budget
            possible = [b for b in range(1 << n) if b.bit_count() == 4
                        and penalty(closure(T + (b,)),n) <= budget]
            assert 2*len(T) + CAP[union(possible).bit_count()] - (n-5) - budget <= 12


def choices(cells, k):
    # Points in a cell have identical membership in all preceding
    # masks. Up to permutations fixing these masks, only the counts
    # selected from each cell matter.
    if k == 0:
        yield 0
    elif cells:
        first = cells[0]
        for j in range(min(k,len(first))+1):
            for b in choices(cells[1:],k-j):
                yield b | sum(first[:j])


def high(H, cells, budget, first_size):
    # H stores complements of proper members of sizes 6,7,8.
    # Their intersections must be in H or empty. Insert small
    # complements first, so all nontrivial proper intersections
    # needed by a new member must have been inserted already.
    yield H
    for k in range(first_size,4):
        if budget < 4-k:
            continue
        for c in choices(cells,k):
            if c in H or any(c & x and (c & x) not in H for x in H):
                continue
            refined = [[i for i in C if bool(i & c) == bit]
                       for C in cells for bit in (False,True)]
            yield from high(H+(c,), [C for C in refined if C],
                            budget-(4-k), k)


def nine(H):
    # n=9 implies the full set is present, contributing a penalty
    # of 4. With at most four triples, it is enough that a4 <= 8+r.
    r = sum(4-c.bit_count() for c in H)
    target = 8+r
    # If all four-sets pairwise meet in at least three points, there
    # are at most six. Indeed fix two, say 1234,1235. All other
    # four-sets either contain 123 or are contained in 12345. A set
    # of the first type outside 12345 forbids the second type unless
    # it also contains 123.
    # Otherwise fix A,B with |A union B| >= 6. Every four-set X
    # is contained in some member of size 6,7,8. If X unions with
    # neither A nor B to size >= 6, both add at most one point to X,
    # so X is contained in A union B, of size exactly 6.
    def allowed(b):
        return all(not (z & ~b) or (z & ~b) in H for z in H)

    def together(x,y):
        z = x | y
        return ((511 ^ z) in H if z.bit_count() >= 6 else allowed(z))

    B = [x for x in range(512) if x.bit_count() == 4
         and any(not (x & z) for z in H) and allowed(x)]
    neighbors = {x: {y for y in B if x != y and together(x,y)} for x in B}
    # A family violating the target must form a clique. Delete any
    # vertex whose closed neighborhood cannot support that many sets.
    V = set(B)
    while len(V) > target:
        remove = set()
        for x in V:
            L = (neighbors[x] & V) | {x}
            if min(len(L), CAP[union(L).bit_count()]) <= target:
                remove.add(x)
        if not remove:
            break
        V -= remove
    if len(V) <= target:
        return
    # Properly color the graph. Every clique uses distinct colors.
    for order in (B, sorted(B, key=lambda x: -len(neighbors[x]))):
        colors = []
        for x in order:
            if x not in V:
                continue
            for color in colors:
                if not color & neighbors[x]:
                    color.add(x)
                    break
            else:
                colors.append({x})
        if len(colors) <= target:
            return
    raise AssertionError(H)


if __name__ == "__main__":
    small()
    count = 0
    # For r>=11 the crude bound a4<=19 is enough. Symmetries need
    # not be removed completely, so isomorphic cases can recur.
    for H in high((), [list(1 << i for i in range(9))], 10, 1):
        nine(H)
        count += 1
    print("PASS for at most nine points,", count, "high families checked")
