"""Export an interval or a fixed value of the four-set count for one 149-member order."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from mixed_cones import center_mask, extension, marked_masks, orbit_rows, profiles, rank, write_conic_model

POINTS, MEMBERS = 16, 149
PARTS = [2, 2] + [1] * 12
RESIDUAL = MEMBERS - POINTS - 2


def linear_rows(low, high):
    if not 0 <= low <= high <= RESIDUAL:
        raise ValueError("Expected bounds between zero and 131.")
    marks = marked_masks(PARTS)
    counts = Counter(mask.bit_count() for mask in marks)
    assert counts == Counter({16: 1, 15: 14, 14: 2})
    base = extension.model(POINTS, MEMBERS, 0, ())
    for b in range(3, POINTS + 1):
        base.eq([(rank.S(b), 1)], "mark-count", b, bb=counts[b])

    centers = center_mask(PARTS)
    populations = list(profiles(PARTS))

    yield from base.values()
    yield [(rank.F(4), 1)], high
    yield [(rank.F(4), -1)], -low
    for a in range(3, POINTS - 1):
        keys = [rank.k(a, 4, u) for u in extension.union_sizes(POINTS, a, 4)]
        yield [(v, 1) for v in keys] + [(rank.F(a), -high)], 0
        yield [(v, -1) for v in keys] + [(rank.F(a), low)], 0
    for s, _ in populations:
        if 4 <= s.bit_count() <= POINTS-2 and s not in marks and (s & centers).bit_count() < 3:
            yield [(("orbit", s), 1)], 0
    for _, row in orbit_rows(PARTS, rank, extension.union_sizes, 4,
                             members=MEMBERS, populations=populations):
        yield row



def export(output, low, high, objective=None):
    return write_conic_model(output, POINTS, MEMBERS, linear_rows(low, high), mark_masks=marked_masks(PARTS),
                             scalar_psd=True, objective=(4, objective) if objective else None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("low", type=int)
    parser.add_argument("high", type=int)
    parser.add_argument("--objective", type=int, choices=[-1, 1],
                        help="minimize this multiple of the four-set count")
    args = parser.parse_args()
    print(json.dumps(export(args.output, args.low, args.high, args.objective)))
