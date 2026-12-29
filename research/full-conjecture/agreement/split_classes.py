"""Replay the two-remaining-point replacements, using the standard library."""
from itertools import product, permutations


def require(ok):
    if not ok:
        raise ValueError("failed replacement")


def traces(mask):
    return [i for i in range(8) if mask & (1 << i)]


# The first six masks refer to A and S, the next three to H.
# Full bases are ordered 3,13,14 and then the listed proper parts.
three = {
    (): (130, 68, 80, 207, 243, 85),
    (5,): (34, 68, 80, 255, 255, 85, 51),
    (5, 10): (160, 12, 80, 255, 245, 255, 245, 15),
    (5, 9): (34, 68, 80, 255, 255, 85, 172, 255),
    (5, 6, 9): (10, 132, 80, 255, 255, 245, 255, 245, 15),
    (5, 6, 9, 10): (130, 68, 80, 255, 255, 255, 255, 85, 139, 255),
}
two = (1, 1, 1, 12, 10, 1, 12, 10, 15, 15, 13, 11, 13, 11)


def images(parts):
    for swap, flip in product((0, 1), repeat=2):
        yield tuple(sorted((3-(x & 3) if swap else x & 3)
                           + (12-(x & 12) if flip else x & 12) for x in parts))


def check(parts, shared, r, masks):
    # Exterior bits 1,2,4,8 for Y, 16,32 for z,w, then four X representatives.
    h = [49 | shared | 128 | 256, 50 | shared | 128 | 512, 60 | 256 | 512]
    bases = [15, 31, 47, 49, 50, 60] + h + [48+x for x in (3, 13, 14)+parts]
    old = [1]*6 + [4]*3 + [8]*(len(bases)-9)
    require(len(masks) == len(bases) and all(0 <= m < 1 << r for m in masks))
    # All possible additional full bases in U are unchanged. Include both
    # optional ones for the union test, even when not forced.
    inside = {b: traces(m) for b, m in zip(bases, masks) if b < 64}
    for x in (7, 11, 15):
        inside[48+x] = list(range(r))
    rows = [(b, t) for b in inside for t in inside[b]]
    for (a, t), (b, u) in product(rows, repeat=2):
        require(t | u in inside[a | b])
    for i in range(3):
        out = traces(masks[6+i])
        for t in out + traces(masks[3+i]):
            for u in range(r):
                require(t | u in out)
    new = [m.bit_count() for m in masks]
    require(sum(new) < sum(old))
    for mark in (1, 2, 4):
        if mark < r:
            require(sum(1 if t & mark else -1 for m in masks for t in traces(m)) <= 0)
    for bit in range(10):
        delta = sum((8*b-r*a)*(1 if base & (1 << bit) else -1)
                    for base, a, b in zip(bases, old, new))
        require(delta <= 2*r)
    return len(rows)**2


seen = set()
pairs = 0
for parts in [*three, (5, 6)]:
    orbit = set(images(parts))
    require(not seen.intersection(orbit))
    seen.update(orbit)
    for shared in (0, 4, 8):
        if parts in three:
            v = three[parts]
            table = (3, 3, 3) + v[:3] + (170, 204, 240) + v[3:]
            pairs += check(parts, shared, 8, table)
        else:
            pairs += check(parts, shared, 4, two)
require(len(seen) == 16)
print("Patterns", len(seen), "representatives", len(three)+1)
print("Ordered row pairs checked", pairs)


def assign(left, right):
    # Use bits b,c,d in the order of the proof.
    marks = (1, 2, 4)
    b, c, d = next((b, c, d) for b, c, d in permutations(marks)
                   if not b & left and not c & right)
    added = [b]*3
    for i in marks:
        extra = next(e for e in (c, d, b) if e != i and
                     not (i & left and e == b) and not (i & right and e == c))
        added.append(i | extra)
    removed = [t for bit in (b, c) for t in range(8) if bit & t]
    for m in marks:
        require(sum(1 if t & m else -1 for t in added)
                <= sum(1 if t & m else -1 for t in removed))


cases = [(l, r) for l, r in product(range(7), repeat=2) if not l & r]
for l, r in cases:
    assign(l, r)
print("Disjoint proper index pairs", len(cases))
