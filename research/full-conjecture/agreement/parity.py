"""Sign and closure checks for the three replacements. No solver needed."""
from itertools import combinations_with_replacement, permutations, product


def require(ok):
    if not ok:
        raise ValueError("parity check failed")


def traces(m):
    return [t for t in range(4) if m >> t & 1]


# A, S, H in that order. Bit t of a mask allows trace t.
first_test = (1, 1, 1, 2, 4, 0, 10, 12, 14)
second_test = (1, 0, 0, 1, 2, 4, 15, 10, 12)
third_test = first_test[:-1] + (8,)
for masks in (first_test, second_test, third_test):
    rows = [t for m in masks for t in traces(m)]
    require(len(rows) == (10 if masks == third_test else 12))
    for b in (1, 2):
        require(sum(1 if t & b else -1 for t in rows) == 0)
    for i in range(3):
        out = traces(masks[6+i])
        for t in out + traces(masks[3+i]):
            for u in range(4):
                require(t | u in out)
        require(masks[i] in (0, 1) and masks[3+i].bit_count() <= 1)
    require(sum(masks[:3]) in (1, 3))


def margin(masks):
    return 4*f + sum(m.bit_count()*v for m, v in zip(masks, signs))


# Five signed terms besides f is the largest unscaled projection.
# At f <= -5 no such sum can be positive.
counts = [0]*7
for signs in product((-1, 1), repeat=9):
    if any(signs[i] > signs[i+3] for i in range(3, 6)):
        continue
    A, S, H = [frozenset(i for i in range(3) if signs[j+i] == 1)
               for j in (0, 3, 6)]
    for f in range(-4, 3):
        old = 8*f + sum(signs[:6]) + 4*sum(signs[6:])
        if old > -2:
            continue
        if margin(first_test) > 0:
            require(old == -2 and margin(first_test) == 2)
            if f % 2 == 0:
                require(f == -2 and len(H) == 3)
                require((len(A) == 3 and S in ({0}, {1})) or
                        (len(A) == 2 and S == {0, 1}))
                counts[0] += 1
            else:
                require(f == -1 and len(A) == 3 and S in ({0}, {1})
                        and H == S | {2})
                counts[1] += 1
        if f % 2 == 0:
            if margin(third_test) > 0:
                require(f == 0 and old == -2 and margin(third_test) == 2)
                require(len(A) == 3 and S == H and S in ({0}, {1}))
                counts[5] += 1
            if f + signs[3] + signs[6] > 0:
                require(f == 0 and 0 in S and H == {0})
            if f + signs[0] + signs[6] > 0:
                require(f == 0 and 0 in A and H == {0})
                counts[6] += 1
            continue
        if margin(second_test) > 0:
            require(margin(second_test) == 2 and f == -1)
            require(0 in A and len(A) <= 2 and S == H and 0 in H and len(H) == 2)
            require(old == 2*len(A)-6)
            counts[2] += 1
        if f + signs[0] > 0:
            require(f == 1 and 0 in A and not H and not S)
            counts[3] += 1
        if f + sum(signs[6:]) + signs[3] + signs[4] > 0:
            require({0, 1} <= S)
            counts[4] += 1
require(min(counts) > 0)
print("Winning sign patterns", counts)


def rename(mask, perm):
    return sum(perm[i] for i in range(3) if mask >> i & 1)


bits = (1, 2, 4)
types = set()
for cols in combinations_with_replacement(product(range(1, 7), (3, 5, 6)), 4):
    if any({bool(a & i) for a, s in cols if s & j} != {False, True}
           for i, j in product(bits, repeat=2)):
        continue
    if len({tuple(bool(a & i) for a, s in cols) for i in bits}) < 3:
        continue
    if {s for a, s in cols} != {3, 5, 6}:
        continue
    types.add(min(tuple(sorted((rename(a, p), rename(s, q)) for a, s in cols))
                  for p, q in product(permutations(bits), repeat=2)))
require(types == {((1, 3), (2, 5), (5, 5), (6, 6))})
print("Four-column types", sorted(types))
