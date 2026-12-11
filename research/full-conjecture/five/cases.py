"""Enumerate local obligations for verify.cpp. All sets are bit masks."""
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from joint import joint

if not __debug__:
    raise RuntimeError("Enable Python assertions")


def bits(mask):
    return tuple(1 << j for j in range(mask.bit_length()) if mask >> j & 1)


@cache
def automorphisms(n, edges):
    result = []
    for pi in permutations(range(n)):
        def image(x):
            return sum(1 << pi[j] for j in range(n) if x >> j & 1)
        if {image(e) for e in edges} == set(edges):
            result.append([image(x) for x in range(1 << n)])
    return result


def all_singles(edges, extra):
    return all(any(x & e == i for x in edges + extra)
               for e in edges for i in bits(e))


def irredundant(row):
    for a in row:
        smaller = 0
        for b in row:
            if a != b and a & b == b:
                smaller |= b
        if a == smaller:
            return False
    return True


def p2():
    """abc, cde. Indispensable exterior traces without zero."""
    edges = (7, 28)
    maps = automorphisms(5, edges)
    for length in range(7):
        for row in combinations(range(1, 32), length):
            if not irredundant(row) or not all_singles(edges, row):
                continue
            if any(tuple(sorted(f[x] for x in row)) < row for f in maps):
                continue
            if row in ((1, 2, 4, 8, 16), (1, 2, 5, 6, 8, 16)):
                continue
            yield row


PERMS = list(permutations(range(5)))
LOCAL = automorphisms(3, (7,))


@cache
def canon(row):
    return min(tuple(f[x] for x in row) for f in LOCAL)


def change(row, p):
    return canon(tuple(row[j] for j in p))


def isolated():
    return sorted({canon(row) for row in product(range(8), repeat=5)
                   if {1, 2, 4} <= set(row)})


def canonical_group(group):
    return min(tuple(sorted(change(x, p) for x in group)) for p in PERMS)


def compatible(a, b):
    # Two isolated triples require a partial/empty slot in one direction.
    return any((x == 0 and 0 < y < 7) or (y == 0 and 0 < x < 7)
               for x, y in zip(a, b))


def isolated_pairs():
    words = isolated()
    assert len(words) == 425
    # Fix one row up to permutations of slots, permit arbitrary second row.
    first = {min(change(a, p) for p in PERMS) for a in words}
    pairs = set()
    for a in first:
        for b in words:
            if compatible(a, b):
                x, y = canonical_group((a, b))
                pairs.add(tuple(sorted(i | (j << 3) for i, j in zip(x, y))))
    left = {(1, 2, 8, 16, 36), (1, 8, 10, 16, 36),
            (1, 8, 16, 34, 36), (8, 9, 16, 34, 36)}
    assert left <= pairs and len(pairs) == 432
    adj = {x: set() for x in words}
    for row in left:
        for p in PERMS:
            a = change(tuple(x & 7 for x in row), p)
            b = change(tuple(x >> 3 for x in row), p)
            assert compatible(a, b) and a != b
            adj[a].add(b)
            adj[b].add(a)
    triangles = {canonical_group((a, b, c)) for a in words for b in adj[a]
                 for c in adj[a] & adj[b]}
    assert triangles == {((0, 0, 1, 2, 4), (1, 2, 0, 0, 4), (1, 2, 1, 4, 0))}
    assert tuple(sum(row[j] << (3*i) for i, row in enumerate(next(iter(triangles))))
                 for j in range(5)) == (72, 144, 65, 258, 36)
    return sorted(pairs - left)


def end(a, b, c):
    """Allowed multisets of five traces at an end with one outside trace c."""
    ground = a | b
    masks = [x for x in range(ground+1) if x & ground == x]
    assert c and c & ground == c
    needed = [i for i in bits(ground) if i != c]
    out = {tuple(sorted(needed + list(tail)))
           for tail in combinations_with_replacement(masks, 5-len(needed))}
    if (a & b).bit_count() == 1:
        for wing in (a, b):
            shared = a & b
            special = list(bits(ground ^ shared)) + [i | shared for i in bits(wing ^ shared)]
            if c in special:
                special.remove(c)
                out.add(tuple(sorted(special)))
    else:
        assert (a & b).bit_count() == 2
    return out


def connected(edges):
    """Glue the restrictions on the two end pairs, aligning all five slots."""
    ground = 0
    for e in edges:
        ground |= e
    n = ground.bit_length()
    assert ground == (1 << n)-1
    maps = automorphisms(n, edges)
    ends = []
    for a, b in (edges[:2], edges[-2:]):
        support = a | b
        others = [e & support for e in edges if e not in (a, b) and e & support]
        assert len(others) == 1
        ends.append((support, end(a, b, others[0])))
    (left, L), (right, R) = ends
    assert left | right == ground
    def key(row):
        return tuple(x & left & right for x in row)
    choices = {}
    for row in R:
        for t in permutations(row):
            choices.setdefault(key(t), set()).add(t)
    seen = set()
    for a in L:
        for b in choices.get(key(a), ()):
            row = tuple(x | y for x, y in zip(a, b))
            if not all_singles(edges, row):
                continue
            seen.add(min(tuple(sorted(f[x] for x in row)) for f in maps))
    return sorted(seen)


def emit(tag, rows):
    count = 0
    for row in rows:
        print(tag, len(row), *row)
        count += 1
    return count


if __name__ == '__main__':
    assert emit(1, p2()) == 6472
    assert emit(2, isolated_pairs()) == 428
    # D3 uses the double intersection first, with its common triple in the middle.
    for n, edges in enumerate(((11, 7, 52), (7, 28, 112), (7, 11, 52, 224),
                               (7, 28, 112, 448)), start=6):
        assert emit(n, connected(edges)) == [4, 7, 15641, 4549][n-6]
    for n in (4, 5):
        for row, price in joint(n):
            print(n, len(row), *row, *price)
    print(0)
