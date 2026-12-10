"""Distinguish one of the 24 four-sets and include its known vector in the Gram blocks."""
import argparse
from collections import defaultdict
from pathlib import Path
import sys

from four_sets import PARTS, POINTS, MEMBERS, center_mask, extension, linear_rows, marked_masks, rank, write_conic_model

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "size139"))
from anchor_orbits import Orbits


def placements():
    centers = center_mask(PARTS)
    return {s: w for s, w in Orbits(PARTS, 0).profiles()
            if s.bit_count() == 4 and (s & centers).bit_count() >= 3}


def export(path, anchor, absent=(), objective=None):
    if anchor not in placements():
        raise ValueError(f"Choose one of the canonical masks {list(placements())}.")
    if anchor in absent or not set(absent) <= placements().keys():
        raise ValueError("Unexpected excluded rank-four orbit.")
    marks = marked_masks(PARTS)
    centers = center_mask(PARTS)
    coarse = Orbits(PARTS, 0)
    group = Orbits(PARTS, anchor)
    sizes = dict(group.profiles())
    active = {s: w for s, w in sizes.items() if 4 <= s.bit_count() <= POINTS - 2
              and s not in marks and (s & centers).bit_count() >= 3}
    assert active[anchor] == 1
    splits = defaultdict(list)
    partners = defaultdict(list)
    arcs = set()
    ends = [(0, 1), (2, 3)]
    for s in active:
        key = ("refined", s)
        splits[coarse.representative(s)].append((key, -1))
        partners[s.bit_count(), (s | anchor).bit_count()].append((key, -1))
        forced = [s | mask for mask in [*marks, anchor]]
        forced.extend(s | (1 << leaf) for center, leaf in ends if s & (1 << center))
        for mask in forced:
            t = group.representative(mask)
            if t != s and t not in marks:
                arcs.add((s, t))

    # Ordinary marked rows all have size at least 14. Use their otherwise
    # zero W(a,4,u) coordinate for the Gram cross term with the chosen four-set.
    single = {(a, u): rank.W(a, 4, u) for a in range(3, POINTS - 1)
              for u in extension.union_sizes(POINTS, a, 4)}
    ordinary_zeros = set(single.values())

    def equal(terms):
        yield terms, 0
        yield [(v, -c) for v, c in terms], 0

    def rows():
        for terms, rhs in linear_rows(24, 24):
            yield [(v, c) for v, c in terms if v not in ordinary_zeros], rhs
        for s in absent:
            yield [(("orbit", s), 1)], 0
        for s, w in active.items():
            yield [(("refined", s), 1)], w
        yield [(("refined", anchor), -1)], -1
        for s, terms in splits.items():
            yield from equal([(("orbit", s), 1)] + terms)
        for (a, u), key in single.items():
            yield from equal([(key, 1)] + partners[a, u])
            # When the anchor and both partners have rank four, the distinguished
            # row and column meet once, at the pair (anchor, anchor).
            multiplicity = 2 if a == 4 else 1
            overlap = int(a == u == 4)
            yield [(key, multiplicity), (rank.k(a, 4, u), -1)], overlap
        for s, t in sorted(arcs):
            terms = [(("refined", s), sizes[t])]
            if t in active:
                terms.append((("refined", t), -sizes[s]))
            yield terms, 0

        cap = (MEMBERS-1)//2-POINTS
        for size, copies, inside, start, _ in group.groups:
            center = sum(1 << (start + size*i) for i in range(copies))
            inside_leaves = center * ((1 << inside)-1) * 2
            outside_leaves = center * ((1 << (size-1-inside))-1) * (1 << (inside+1))
            for mask, bound in ((center, cap), (inside_leaves, cap-4), (outside_leaves, cap-4)):
                if mask:
                    yield [(("refined", s), (s & mask).bit_count()) for s in active], mask.bit_count()*bound

    return write_conic_model(path, POINTS, MEMBERS, rows(), mark_masks=marks+[anchor], scalar_psd=True, objective=objective)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("anchor", type=int)
    parser.add_argument("--absent", type=int, nargs="+", default=(),
                        help="Previously excluded four-set orbits to omit.")
    parser.add_argument("--minimize-rank", type=int, choices=range(5, POINTS-1))
    args = parser.parse_args()
    print(export(args.output, args.anchor, args.absent,
                 (args.minimize_rank, 1) if args.minimize_rank else None))
