"""Export the rank, entropy and marked-orbit conic model of a specified star order."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys

SOLVER = Path(__file__).resolve().parents[2] / "fifteen/solver"
sys.path.insert(0, str(SOLVER))
from conic_build import extension, rank, write_conic_model
from conic_orbits import components, orbit_rows
from star_orders import center_mask, marked_masks, profiles


def export(output, n, m, triples, parts, scalar_psd=False, three_centers=False):
    if not (15 <= n <= 21 and 137 <= m <= 149 and m % 2 and 0 <= triples <= n//3):
        raise ValueError("expected a frontier case at 137 through 149 members")
    if n != sum(parts) or not parts or min(parts) < 1 or max(parts) > n-3 or parts != sorted(parts, reverse=True):
        raise ValueError("expected a decreasing normalized partition of the ground set")
    marks = marked_masks(parts)
    counts = Counter(b.bit_count() for b in marks)
    base = extension.model(n, m, triples, ())
    for b in range(3, n+1):
        base.eq([(rank.S(b), 1)], "mark-count", b, bb=counts[b])

    def linear_rows():
        yield from base.values()
        # Exact orbit incidences also impose sum_u W_abu = S_b F_a.
        # Preserve the row order of increasing concrete mask enumeration.
        blocks = components(parts)
        def first_mask(item):
            mask, _ = item
            first = 0
            for size, copies, offset in blocks:
                blockmask = (1 << size)-1
                for j in range(copies):
                    bits = (mask >> (offset + j*size)) & blockmask
                    first |= bits << (offset + (copies-j-1)*size)
            return first
        populations = sorted(profiles(parts), key=first_mask)
        if three_centers:
            centers = center_mask(parts)
            for mask, _ in populations:
                if (3 if triples else 4) <= mask.bit_count() <= n-2 and mask not in marks and (mask & centers).bit_count() < 3:
                    yield [(("orbit", mask), 1)], 0
        rows = orbit_rows(parts, rank, extension.union_sizes, 3 if triples else 4,
                          members=m, populations=populations)
        for _, row in rows:
            yield row

    data = write_conic_model(output, n, m, linear_rows(), mark_masks=marks, scalar_psd=scalar_psd)
    return dict(points=n, members=m, triples=triples, parts=parts, **data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("n", type=int)
    parser.add_argument("m", type=int)
    parser.add_argument("triples", type=int)
    parser.add_argument("parts", nargs="+", type=int)
    parser.add_argument("--three-centers", action="store_true", help="require every residual set to meet at least three stars")
    parser.add_argument("--scalar-psd", action="store_true",
                        help="write 1-by-1 PSD blocks as nonnegative scalars for COPT")
    args = parser.parse_args()
    print(json.dumps(export(args.output, args.n, args.m, args.triples, args.parts, args.scalar_psd, args.three_centers)))
