"""Export a marked conic model for one allowed position of the unique triple."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "fifteen/solver"))
from conic_build import extension, rank, write_conic_model
from anchor_orbits import Orbits, triple_placements


def export(path, parts, triple, four_bounds=None):
    n = sum(parts)
    m = 139
    if n != 18 or list(parts) != sorted(parts, reverse=True) or min(parts) < 1:
        raise ValueError("Expected a descending partition of 18.")
    if triple not in triple_placements(parts):
        raise ValueError("Expected an orbit representative on three centers.")
    if four_bounds is not None and not 0 <= four_bounds[0] <= four_bounds[1] <= m-n-2:
        raise ValueError("Four-set bounds must lie within the residual size.")

    group = Orbits(parts, triple)
    top = (1 << n) - 1
    marks = {top}
    centers = offset = 0
    edges = []
    for size in parts:
        centers |= 1 << offset
        marks.add(top ^ (((1 << size) - 1) << offset))
        for leaf in range(offset + 1, offset + size):
            marks.add(top ^ (1 << leaf))
            edges.append((offset, leaf))
        offset += size
    counts = Counter(mark.bit_count() for mark in marks)
    base = extension.model(n, m, 1, ())
    for a in range(3, n + 1):
        base.eq([(rank.S(a), 1)], "marks", a, bb=counts[a])
    sizes = dict(group.profiles())
    residual = {s: w for s, w in sizes.items() if 3 <= s.bit_count() <= n-2
                and s not in marks and (s & centers).bit_count() >= 3
                and (s.bit_count() != 3 or s == triple)}
    assert residual[triple] == 1

    def orbit(s):
        return ("orbit", s)

    def rows():
        yield from base.values()
        if four_bounds is not None:
            low, high = four_bounds
            yield [(rank.F(4), 1)], high
            yield [(rank.F(4), -1)], -low
            for a in range(3, n-1):
                partners = [rank.k(a, 4, u) for u in extension.union_sizes(n, a, 4)]
                yield [(p, 1) for p in partners] + [(rank.F(a), -high)], 0
                yield [(p, -1) for p in partners] + [(rank.F(a), low)], 0

        arcs = set()
        layers = defaultdict(list)
        with_mark = defaultdict(list)
        with_triple = defaultdict(list)
        for s, w in residual.items():
            yield [(orbit(s), 1)], w
            a = s.bit_count()
            layers[a].append((orbit(s), -1))
            with_triple[a, (s | triple).bit_count()].append((orbit(s), -1))
            counts = Counter((b.bit_count(), (s | b).bit_count()) for b in marks)
            for (b, u), frequency in counts.items():
                with_mark[a, b, u].append((orbit(s), -frequency))
            forced = [s | b for b in [*marks, triple]]
            forced.extend(s | (1 << leaf) for center, leaf in edges if s & (1 << center))
            for image in forced:
                t = group.representative(image)
                if t != s and t not in marks:
                    arcs.add((s, t))

        yield [(orbit(triple), -1)], -1
        for s, t in sorted(arcs):
            terms = [(orbit(s), sizes[t])]
            if t in residual:
                terms.append((orbit(t), -sizes[s]))
            yield terms, 0

        for a in range(3, n-1):
            equalities = [[(rank.F(a), 1)] + layers[a]]
            equalities.extend([(rank.k(a, 3, u), 1)] + with_triple[a, u]
                              for u in extension.union_sizes(n, a, 3))
            equalities.extend([(rank.W(a, b, u), 1)] + with_mark[a, b, u]
                              for b in range(3, n+1) for u in extension.union_sizes(n, a, b))
            for terms in equalities:
                for sign in (1, -1):
                    yield [(var, sign*coefficient) for var, coefficient in terms], 0

        cap = (m-1)//2 - n
        for size, copies, inside, start, _ in group.groups:
            center_mask = sum(1 << (start + size*i) for i in range(copies))
            inside_leaves = center_mask * ((1 << inside) - 1) * 2
            outside_leaves = center_mask * ((1 << (size-1-inside)) - 1) * (1 << (inside+1))
            for mask, bound in ((center_mask, cap), (inside_leaves, cap-4), (outside_leaves, cap-4)):
                if mask:
                    yield [(orbit(s), (s & mask).bit_count()) for s in residual], mask.bit_count()*bound

    return write_conic_model(path, n, m, rows(), mark_masks=sorted(marks), scalar_psd=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("triple", type=int, help="Canonical three-center bit mask.")
    parser.add_argument("parts", type=int, nargs="+")
    parser.add_argument("--four-bounds", nargs=2, type=int)
    args = parser.parse_args()
    print(json.dumps(export(args.output, args.parts, args.triple, args.four_bounds)))
