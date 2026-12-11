"""Export one conic relaxation shared by a specified group of normalized star orders."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "marked"))
sys.path.insert(0, str(HERE.parents[1] / "fifteen/solver"))
from star_orders import center_mask, marked_masks, partitions, profiles
from conic_build import extension, rank, write_conic_model


def conditional(index, a):
    """Use rank zero for the indicator, and positive ranks for residual counts."""
    return ("mix", index, a)


def orbit_bounds(rows, n, triples, shapes, marks, counts, ranks):
    bands = sorted({n-size for shape in shapes for size in shape} | {n-1})
    bounds = defaultdict(list)
    top = (1 << n)-1
    for i, shape in enumerate(shapes):
        centers = center_mask(shape)
        known = set(marks[i])
        layers = defaultdict(list)
        for mask, weight in profiles(shape):
            a = mask.bit_count()
            if a in ranks and mask not in known and (mask & centers).bit_count() >= 3 and (triples or a > 3):
                layers[a].append((mask, weight))
        for a in ranks:
            layer = layers[a]
            capacity = sum(weight for _, weight in layer)
            rows.add([(conditional(i,a), 1), (conditional(i,0), -capacity)], "layer-cap", i, a)
            if not layer:
                continue
            for b in bands:
                if not counts[i][b]:
                    continue
                missing = [top ^ mark for mark in marks[i] if mark.bit_count() == b]
                patterns = {tuple(sorted((mask & block).bit_count() for block in missing))
                            for mask, _ in layer}
                for e in range(1, min(n-b, a)+1):
                    frequencies = [sum(v >= e for v in pattern) for pattern in patterns]
                    bounds[a,b,e].append((i, min(frequencies), max(frequencies)))
    for (a,b,e), limits in bounds.items():
        terms = [(rank.W(a,b,u), 1) for u in extension.union_sizes(n,a,b) if u >= b+e]
        rows.add(terms + [(conditional(i,a), -hi) for i,lo,hi in limits], "hit-hi", a,b,e)
        rows.add([(key,-v) for key,v in terms] + [(conditional(i,a), lo) for i,lo,hi in limits],
                 "hit-lo", a,b,e)


def group_rows(n, m, triples, indices, envelopes=False):
    historical = 15 <= n <= 21 and 137 <= m <= 149 and m % 2 == 1 and 0 <= triples <= n//3
    if not historical and (n, m, triples) != (15, 153, 0):
        raise ValueError("expected a supported normalized frontier case")
    orders = list(partitions(n, n-3))
    if not indices or len(set(indices)) != len(indices) or any(not 0 <= i < len(orders) for i in indices):
        raise ValueError("expected distinct indices of admissible star orders")
    shapes = [orders[i] for i in indices]
    rows = extension.model(n, m, triples, ())
    residual = m-n-2
    k = (m-1)//2-n
    ranks = range(3, n-1)
    mark_ranks = range(3, n+1)
    marks = [marked_masks(shape) for shape in shapes]
    counts = [Counter(mask.bit_count() for mask in seq) for seq in marks]
    for i, shape in enumerate(shapes):
        rows.eq([(conditional(i,a), 1) for a in ranks] + [(conditional(i,0), -residual)], "mass-shape", i)
        rows.eq([(conditional(i,3), 1), (conditional(i,0), counts[i][3]-triples)], "triples-in-shape", i)
        if len(shape) < 4 or 3*triples > len(shape):
            rows.eq([(conditional(i,0), 1)], "invalid-shape", i)
    rows.eq([(conditional(i,0), 1) for i in range(len(shapes))], "mixture", bb=1)
    if envelopes:
        orbit_bounds(rows, n, triples, shapes, marks, counts, ranks)
    for b in mark_ranks:
        rows.eq([(rank.S(b), 1)] + [(conditional(i,0), -c[b]) for i,c in enumerate(counts)], "shape-count", b)
        for a in ranks:
            pairs = [(rank.W(a,b,u), 1) for u in extension.union_sizes(n,a,b)]
            rows.eq(pairs + [(conditional(i,a), -c[b]) for i,c in enumerate(counts)], "shape-marginal", a,b)
    for a in ranks:
        rows.eq([(rank.F(a), 1)] + [(conditional(i,a), -1) for i in range(len(shapes))], "shape-rank", a)
        leaves = [(rank.W(a,b,u), u-b-1) for b in ranks for u in extension.union_sizes(n,a,b) if u > b+1]
        rows.add(leaves + [(rank.F(a), 3-a)], "three-centers", a)
    for b in ranks:
        hits = [(rank.W(a,b,u), u-b-1) for a in ranks for u in extension.union_sizes(n,a,b) if u > b]
        rows.add([(v,1) for v,_ in hits] + [(rank.S(b), -k)], "centers", b)
        rows.add(hits + [(rank.S(b), -(k-4)*(n-b-1))], "leaves", b)
    fixed_ranks = {b for b in mark_ranks if all(c[b] == counts[0][b] for c in counts)}
    known_marks = [mark for mark in marks[0] if mark.bit_count() in fixed_ranks]
    return rows, known_marks


def export(path, n, m, triples, indices, envelopes=False):
    rows, known_marks = group_rows(n, m, triples, indices, envelopes)
    return write_conic_model(path, n, m, rows.values(), mark_masks=known_marks, scalar_psd=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("points", type=int)
    parser.add_argument("members", type=int)
    parser.add_argument("triples", type=int)
    parser.add_argument("indices", nargs="+", type=int)
    parser.add_argument("--envelopes", action="store_true", help="include orbit capacities and mark-intersection bounds")
    args = parser.parse_args()
    print(json.dumps(export(args.output, args.points, args.members, args.triples, args.indices, args.envelopes)))
