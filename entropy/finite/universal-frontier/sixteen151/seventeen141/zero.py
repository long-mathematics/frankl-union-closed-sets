"""Fixed-order triple-free model at 17 points and 141 members."""
from collections import Counter
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
FRONT = HERE.parents[1]
sys.path[:0] = [str(FRONT / "sixteen149"), str(FRONT / "marked")]
from local import extension, local_rows, partitions, rank, write_conic_model
from mixed_cones import center_mask, marked_masks, orbit_rows, profiles

ORDERS = list(partitions(17, 14))


def constraints(parts):
    marks = marked_masks(parts)
    counts = Counter(mask.bit_count() for mask in marks)
    base = extension.model(17, 141, 0, ())
    for b in range(3, 18):
        base.eq([(rank.S(b), 1)], "mark-count", b, bb=counts[b])
    yield from base.values()
    yield from local_rows()
    centers = center_mask(parts)
    populations = list(profiles(parts))
    for s, _ in populations:
        if 4 <= s.bit_count() <= 15 and s not in marks and (s & centers).bit_count() < 3:
            yield [(("orbit", s), 1)], 0
    for _, row in orbit_rows(parts, rank, extension.union_sizes, 4, members=141, populations=populations):
        yield row


def export(path, index):
    if index not in range(len(ORDERS)) or max(ORDERS[index]) > 9:
        raise ValueError("Expected a 17-point order with marks of size at least eight")
    parts = ORDERS[index]
    return write_conic_model(path, 17, 141, constraints(parts), mark_masks=marked_masks(parts), scalar_psd=True)
