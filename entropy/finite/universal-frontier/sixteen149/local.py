"""Four-set union inequalities for every column order on 16 points at 143, 145, 147 or 149 members."""
import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "grouped-cones"))
from export import conditional, extension, group_rows, partitions, rank, write_conic_model


def contained(a, u):
    return rank.k(a, u, u), rank.W(a, u, u)


def local_rows():
    """Sum each integer support over the members of a given output size."""
    for size, facets in json.loads((HERE / "facets.json").read_text()).items():
        u = int(size)
        features = [contained(4, u), (rank.k(4, 4, u),)]
        features.extend(contained(a, u) for a in range(5, u))
        for facet in facets:
            terms = [(variable, weight) for keys, weight in zip(features, facet[:-1], strict=True)
                     for variable in keys]
            yield terms + [(rank.F(u), -facet[-1]), (rank.S(u), -facet[-1])], 0
    # At rank eight each four-set has a unique possible complementary partner.
    yield [(rank.k(4, 4, 8), 1), (rank.k(4, 8, 8), -1), (rank.W(4, 8, 8), -1)], 0


def count_rows(a, low, high):
    """Bound the rank count and its exact pair-count products with each residual rank."""
    if not 3 <= a <= 14 or not 0 <= low <= high <= 131:
        raise ValueError("Invalid residual rank interval")
    yield [(rank.F(a), 1)], high
    yield [(rank.F(a), -1)], -low
    for b in range(3, 15):
        pairs = [(rank.k(a, b, u), 1) for u in extension.union_sizes(16, a, b)]
        yield pairs + [(rank.F(b), -high)], 0
        yield [(variable, -weight) for variable, weight in pairs] + [(rank.F(b), low)], 0


def export(path, triples, indices, low=0, high=None, *, envelopes=True, members=149):
    """Export the common relaxation of a specified group of column orders."""
    if members not in (143, 145, 147, 149):
        raise ValueError("Unsupported member count")
    if high is None:
        high = members - 18
    if not 0 <= low <= high <= members - 18:
        raise ValueError("Four-set interval exceeds the residual family size")
    rows, known_marks = group_rows(16, members, triples, indices, envelopes)

    def all_rows():
        yield from rows.values()
        yield from local_rows()
        yield from count_rows(4, low, high)
        for i in range(len(indices)):
            yield [(conditional(i, 4), 1), (conditional(i, 0), -high)], 0
            yield [(conditional(i, 4), -1), (conditional(i, 0), low)], 0

    return write_conic_model(path, 16, members, all_rows(), mark_masks=known_marks, scalar_psd=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("triples", type=int)
    parser.add_argument("indices", type=int, nargs="+")
    parser.add_argument("--members", type=int, choices=(143, 145, 147, 149), default=149)
    parser.add_argument("--four-counts", type=int, nargs=2, default=(0, None))
    args = parser.parse_args()
    print(json.dumps(export(args.output, args.triples, args.indices, *args.four_counts, members=args.members)))
