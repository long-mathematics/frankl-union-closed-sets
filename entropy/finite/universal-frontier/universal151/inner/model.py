"""Fix a collection of four-sets and every nonempty union they generate."""
from itertools import chain, product
from math import comb, prod
from pathlib import Path
import sys

FRONT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(FRONT / "universal147/higher"))
from anchor import equality
import ground19 as g
import two_points


def first_points(mask, count):
    """Choose a canonical subset with the requested size."""
    answer = 0
    for _ in range(count):
        bit = mask & -mask
        assert bit
        answer |= bit
        mask ^= bit
    return answer


def refine(blocks, anchor):
    return [part for block in blocks for part in (block & anchor, block & ~anchor) if part]


def pair(n, overlap):
    left = 15
    right = (1 << overlap) - 1 | ((1 << (4 - overlap)) - 1) << 4
    full = (1 << n) - 1
    blocks = [left & right, left & ~right, right & ~left, full & ~(left | right)]
    return left, right, [b for b in blocks if b]


def representative(blocks, sizes):
    assert len(blocks) == len(sizes)
    return sum(first_points(b, s) for b, s in zip(blocks, sizes))


def export(path, n, overlap, low, high, third=None, fourth=None, *, edges=False):
    """All logarithmic entropy and Gram constraints use the shared rank exporter."""
    assert n in (18, 19) and overlap in (-1, 2, 3)
    m, k, residual = 149, 74 - n, 147 - n
    assert 0 <= low <= high <= residual
    rank = g.rank
    idx = len(list(g.partitions(n, n - 3))) - 1
    base, _ = g.group_rows(n, m, 0, [idx], True)
    cells = g.weights(rank)
    constant = 4.48 * n * k + two_points.single_gain(n, m, 2, k)
    penalty = [(rank.S(n), constant / residual**2)]
    penalty.extend((rank.F(a), -4.48 * a / residual**2) for a in range(3, n - 1))
    fixed, known = [], []
    blocks = [(1 << n) - 1]
    bounds = []
    if overlap >= 0:
        a, b, blocks = pair(n, overlap)
        fixed = [a, b]
        known = [a, b, a | b]
    for placement in (third, fourth):
        if placement is None:
            continue
        h = representative(blocks, placement)
        assert h.bit_count() == 4 and all((h & x).bit_count() <= overlap for x in fixed)
        for support, cap in bounds:
            assert (h & support).bit_count() <= cap
        previous = 0
        for x in fixed:
            previous |= x
        bounds.append((previous, (previous & h).bit_count()))
        fixed.append(h)
        known = list(dict.fromkeys([*known, h, *(old | h for old in known)]))
        blocks = refine(blocks, h)

    def shape(h):
        return tuple((h & block).bit_count() for block in blocks)

    def intersection(s, e):
        return sum(x for x, full in zip(s, e) if full)

    sizes = tuple(b.bit_count() for b in blocks)
    extras = [shape(h) for h in known]
    ranks = set(map(sum, extras))
    shapes = {s: ("pair-quad", *s) for s in product(*(range(b + 1) for b in sizes))
              if 4 <= sum(s) <= n - 2}
    shape_bounds = [(shape(z), cap) for z, cap in bounds]
    four_shapes = [shape(h) for h in fixed]

    def marked_rows():
        if not known:
            return
        for s, key in shapes.items():
            yield [(key, 1)], prod(comb(b, x) for b, x in zip(sizes, s))
            if s in extras:
                yield [(key, -1)], -1
            if sum(s) == 4 and s not in four_shapes[:2]:
                too_close = any(intersection(s, e) > overlap for e in four_shapes if e != s)
                if too_close or (bounds and intersection(s, shape_bounds[0][0]) > shape_bounds[0][1]):
                    yield [(key, 1)], 0
            if len(bounds) == 2 and sum(s) == 4 and s not in four_shapes[:3]:
                if intersection(s, shape_bounds[1][0]) > shape_bounds[1][1]:
                    yield [(key, 1)], 0
            for e in extras:
                joined = tuple(max(x, y) for x, y in zip(s, e))
                if s != joined and joined in shapes:
                    preimages = prod(comb(b, x) for b, x, full in zip(sizes, s, e) if full)
                    yield [(key, 1), (shapes[joined], -preimages)], 0
        for u in g.extension.union_sizes(n, 4, 4):
            if 4 < u < 8 - overlap:
                yield [(rank.k(4, 4, u), 1)], 0
        for i, size in enumerate(sizes):
            terms = [(key, s[i]) for s, key in shapes.items() if s[i]]
            yield terms, k * size
            yield [(key, -w) for key, w in terms], -2 * size
        for a in range(3, n - 1):
            layer = [(s, key) for s, key in shapes.items() if sum(s) == a]
            yield from equality([(rank.F(a), 1)] + [(key, -1) for s, key in layer])
            for b in ranks:
                for u in g.extension.union_sizes(n, a, b):
                    terms = [(rank.W(a, b, u), 1)]
                    for s, key in layer:
                        ct = sum(a + b - intersection(s, e) == u for e in extras if sum(e) == b)
                        if ct:
                            terms.append((key, -ct))
                    yield from equality(terms)
        for a in range(4, n - 1):
            for b in range(a, n - 1):
                for u in g.extension.union_sizes(n, a, b):
                    terms = []
                    if a in ranks:
                        terms.append((rank.W(b, a, u), 1))
                    if b in ranks:
                        terms.append((rank.W(a, b, u), 1))
                    if terms:
                        duplicate = sum(x.bit_count() == a and y.bit_count() == b
                                        and (x | y).bit_count() == u for x in known for y in known)
                        yield terms + [(rank.k(a, b, u), -1)], duplicate

    def edge_rows():
        if edges:
            terms = [(rank.k(a, a + 1, a + 1), -1) for a in range(4, n - 2)]
            yield terms + [(rank.F(n - 2), -2)], -4 * n
            yield terms + [(rank.F(n - 2), 2)], 0

    tagged = {rank.W(a, b, u) for b in ranks for a in range(3, n - 1)
              for u in g.extension.union_sizes(n, a, b)}
    original = chain(base.values(), g.local_rows(), g.hull_rows(rank),
                     g.leaf_rows(rank, g.extension.caps(n, 0), n, m, range(4, 8)),
                     g.count_rows([idx], n, residual, low, high),
                     g.constraints(rank, g.extension, n, cells),
                     two_points.degree_rows(n, m, 2, k))
    clean = (([(key, c) for key, c in terms if key not in tagged], rhs) for terms, rhs in original)
    return g.write_conic_model(path, n, m, chain(clean, marked_rows(), edge_rows()),
                               mark_masks=g.marked_masks((1,) * n) + known, scalar_psd=True,
                               resolved_outputs=cells, entropy_penalty=penalty)


def build_case(path, row):
    """Reconstruct the archived four-set constraints for one placement."""
    n = row["n"]
    overlap = row["overlap"]
    third = row["third"] or None
    fourth = row["fourth"] or None
    if overlap < 0:
        return export(path, n, overlap, 0, 9)
    lower = 4 if fourth else 3
    return export(path, n, overlap, lower, 147 - n, third, fourth, edges=bool(fourth))
