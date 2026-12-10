"""Conditional Gram models for normalized triple-free 18-point families of 143 or 145 members."""

from itertools import chain
from pathlib import Path
import sys

FRONT = Path(__file__).resolve().parents[2]
sys.path[:0] = [
    str(FRONT / "sixteen149"),
    str(FRONT / "sixteen151/structure"),
    str(FRONT / "marked"),
]
from local import group_rows, local_rows, rank, extension, write_conic_model
from leaf_cubes import rows as leaf_rows
from packing import screen
from star_orders import partitions, marked_masks
from export import conditional

sys.path.insert(0, str(FRONT / "sixteen149/one-triple"))
from output_profiles import hull_rows

N, M = 18, 143
L = M - N - 2
ORDERS = list(partitions(N, N - 3))


def count_rows(lo, hi, members=M):
    if members not in (143, 145) or not 0 <= lo <= hi <= members - N - 2:
        raise ValueError("Invalid four-set interval.")
    for sign, q in ((1, hi), (-1, lo)):
        yield [(rank.F(4), sign)], sign * q
        for a in range(3, N - 1):
            yield (
                [(rank.k(a, 4, u), sign) for u in extension.union_sizes(N, a, 4)]
                + [(rank.F(a), -sign * q)],
                0,
            )


def export(path, ids, lo=0, hi=None, *, members=M, extras=()):
    if hi is None:
        hi = members - N - 2
    case, _ = group_rows(N, members, 0, ids, True)
    marks = [(conditional(i, 0), marked_masks(ORDERS[o])) for i, o in enumerate(ids)]
    rows = chain(
        case.values(),
        local_rows(),
        hull_rows(rank),
        leaf_rows(rank, extension.caps(N, 0), N, members, range(4, 8)),
        count_rows(lo, hi, members),
        extras,
    )
    return write_conic_model(
        path, N, members, rows, mark_mixture=marks, scalar_psd=True
    )


def fixed(path, index, lo=0, hi=None, *, members=M):
    """Exact marked orbit populations at every residual rank of a fixed star order."""
    from collections import Counter
    from conic_orbits import orbit_rows
    from star_orders import center_mask, profiles

    if hi is None:
        hi = members - N - 2
    parts = ORDERS[index]
    marks = marked_masks(parts)
    centers = center_mask(parts)
    pops = list(profiles(parts))
    src = extension.model(N, members, 0, ())
    byrank = Counter(s.bit_count() for s in marks)
    for a in range(3, N + 1):
        src.eq([(rank.S(a), 1)], "mark-count", a, bb=byrank[a])
    forced = [
        ([(("orbit", s), 1)], 0)
        for s, _ in pops
        if 4 <= s.bit_count() <= N - 2
        and s not in marks
        and (s & centers).bit_count() < 3
    ]
    orbit = (
        row
        for _, row in orbit_rows(
            parts, rank, extension.union_sizes, 4, members=members, populations=pops
        )
    )
    rows = chain(
        src.values(),
        forced,
        orbit,
        local_rows(),
        hull_rows(rank),
        leaf_rows(rank, extension.caps(N, 0), N, members, range(4, 8)),
        count_rows(lo, hi, members),
    )
    return write_conic_model(path, N, members, rows, mark_masks=marks, scalar_psd=True)
