"""A mixed Gram model with two fixed four-sets and their forced union."""
from collections import Counter, defaultdict
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from four_sets import MEMBERS, PARTS, POINTS, extension, linear_rows, marked_masks, rank, write_conic_model
from pairs import CENTERS, Filters


def export(path, count, anchors, one_absent=()):
    if len(anchors) not in (1, 2) or len(set(anchors)) != len(anchors):
        raise ValueError("Expected one or two distinct four-sets.")
    if not 21 <= count <= 25:
        raise ValueError("This investigation covers counts 21 through 25.")
    coarse = Filters([])
    marks = marked_masks(PARTS)
    for q in anchors:
        if q.bit_count() != 4 or (q & CENTERS).bit_count() < 3 or coarse.canonical(q) in one_absent:
            raise ValueError("Ineligible anchor.")
    known = sorted(set(anchors) | {anchors[0] | anchors[-1]})
    layers = sorted({s.bit_count() for s in known})
    group = Filters(anchors)
    sizes = dict(group.profiles())
    active = {s: w for s, w in sizes.items() if 4 <= s.bit_count() <= POINTS-2
              and s not in marks and (s & CENTERS).bit_count() >= 3}
    assert all(active[s] == 1 for s in known)
    splits = defaultdict(list)
    z = defaultdict(list)
    arcs = set()
    for s in active:
        key = ("refined", s)
        splits[coarse.canonical(s)].append((key, -1))
        for k in known:
            z[s.bit_count(), k.bit_count(), (s | k).bit_count()].append((key, -1))
        forced = [s | k for k in [*marks, *known]]
        forced.extend(s | (1 << leaf) for center, leaf in ((0,1),(2,3)) if s & (1 << center))
        for image in forced:
            t = group.canonical(image)
            if t != s and t not in marks:
                arcs.add((s, t))
    overlap = Counter((s.bit_count(), t.bit_count(), (s | t).bit_count()) for s in known for t in known)
    tagged = {rank.W(a, b, u) for a in range(3, POINTS-1) for b in layers
              for u in extension.union_sizes(POINTS, a, b)}
    assert max(layers) < min(k.bit_count() for k in marks)

    def equal(terms):
        yield terms, 0
        yield [(v, -c) for v, c in terms], 0

    def rows():
        for terms, rhs in linear_rows(count, count):
            yield [(v, c) for v, c in terms if v not in tagged], rhs
        for c in one_absent:
            yield [(("orbit", c), 1)], 0
        for s, w in active.items():
            yield [(("refined", s), 1)], w
        for k in known:
            yield [(("refined", k), -1)], -1
        for c, terms in splits.items():
            yield from equal([(("orbit", c), 1)] + terms)
        for a in range(3, POINTS-1):
            for b in layers:
                for u in extension.union_sizes(POINTS, a, b):
                    key = rank.W(a,b,u)
                    yield from equal([(key, 1)] + z[a,b,u])
                    terms = [(key, 1), (rank.k(a,b,u), -1)]
                    if a in layers:
                        terms.append((rank.W(b,a,u), 1))
                    yield terms, overlap[a,b,u]
        for s, t in sorted(arcs):
            terms = [(("refined", s), sizes[t])]
            if t in active:
                terms.append((("refined", t), -sizes[s]))
            yield terms, 0
        cap = (MEMBERS-1)//2-POINTS
        for size, offsets in group.groups:
            mask = sum(1 << j for j in offsets)
            for axes, bound in [(mask, cap)] + ([(mask << 1, cap-4)] if size == 2 else []):
                yield [(("refined", s), (s & axes).bit_count()) for s in active], axes.bit_count()*bound

    return write_conic_model(path, POINTS, MEMBERS, rows(), mark_masks=marks+known, scalar_psd=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("count", type=int)
    parser.add_argument("anchors", nargs="+", type=int)
    parser.add_argument("--absent", nargs="*", type=int, default=(),
                        help="Previously excluded single-anchor orbits for this count.")
    args = parser.parse_args()
    print(json.dumps(export(args.output, args.count, args.anchors, one_absent=args.absent)))
