"""Grouped and fixed star-order models for 17 points, 145 members and no triples."""

from collections import Counter
from itertools import chain
from pathlib import Path
import sys

FRONT = Path(__file__).resolve().parents[2]
sys.path[:0] = [
    str(FRONT / "sixteen149"),
    str(FRONT / "sixteen151/structure"),
    str(FRONT / "marked"),
]
from local import extension, group_rows, local_rows, rank, write_conic_model
from leaf_cubes import rows as leaf_rows
from packing import screen
from star_orders import center_mask, marked_masks, partitions, profiles
from export import conditional
from conic_orbits import orbit_rows

sys.path.insert(0, str(FRONT / "sixteen149/one-triple"))
from output_profiles import hull_rows

N, M = 17, 145
L = M - N - 2
ORDERS = list(partitions(N, N - 3))


def count_rows(low, high):
    if not 0 <= low <= high <= L:
        raise ValueError("Invalid four-set interval")
    for sign, bound in ((1, high), (-1, low)):
        yield [(rank.F(4), sign)], sign * bound
        for a in range(3, N - 1):
            pairs = [(rank.k(a, 4, u), sign) for u in extension.union_sizes(N, a, 4)]
            yield pairs + [(rank.F(a), -sign * bound)], 0


def local(low, high):
    return chain(
        local_rows(),
        hull_rows(rank),
        leaf_rows(rank, extension.caps(N, 0), N, M, range(4, 8)),
        count_rows(low, high),
    )


def grouped(path, indices, low=0, high=L, *, products=False, refined=False):
    base, _ = group_rows(N, M, 0, indices, True)
    marks = [
        (conditional(i, 0), marked_masks(ORDERS[o])) for i, o in enumerate(indices)
    ]
    cells, mass = refinement(refined)
    extras = product_rows(low, high) if products else ()
    bounds = (
        [
            ([(conditional(i, 4), s), (conditional(i, 0), -s * q)], 0)
            for i in range(len(indices))
            for s, q in ((1, high), (-1, low))
        ]
        if products
        else []
    )
    return write_conic_model(
        path,
        N,
        M,
        chain(base.values(), local(low, high), extras, bounds, mass),
        mark_mixture=marks,
        scalar_psd=True,
        resolved_outputs=cells,
    )


def fixed(path, order, low=0, high=L, *, highest=0, products=False, refined=False):
    parts = ORDERS[order]
    marks, centers = marked_masks(parts), center_mask(parts)
    pops = list(profiles(parts))
    src = extension.model(N, M, 0, ())
    counts = Counter(mask.bit_count() for mask in marks)
    for a in range(3, N + 1):
        src.eq([(rank.S(a), 1)], "mark-count", a, bb=counts[a])
    banned = [
        ([(("orbit", s), 1)], 0)
        for s, _ in pops
        if 4 <= s.bit_count() <= N - 2
        and s not in marks
        and (s & centers).bit_count() < 3
    ]
    orbit = (
        row
        for _, row in orbit_rows(
            parts, rank, extension.union_sizes, 4, members=M, populations=pops
        )
    )
    from projection import blocks

    extra = product_rows(low, high) if products else ()
    cells, mass = refinement(refined)
    return write_conic_model(
        path,
        N,
        M,
        chain(src.values(), banned, orbit, local(low, high), extra, mass),
        mark_masks=marks,
        scalar_psd=True,
        extra_gram=blocks(parts, highest) if highest else None,
        resolved_outputs=cells,
    )


def product_rows(low, high):
    for b in range(8, N + 1):
        pairs = [(rank.W(4, b, u), 1) for u in extension.union_sizes(N, 4, b)]
        yield pairs + [(rank.S(b), -high)], 0
        yield [(k, -v) for k, v in pairs] + [(rank.S(b), low)], 0
    pairs = [(rank.k(4, 4, u), 1) for u in extension.union_sizes(N, 4, 4)]
    yield pairs + [(rank.F(4), -low - high)], -low * high
    for q in range(low, high):
        yield [(k, -v) for k, v in pairs] + [(rank.F(4), 2 * q + 1)], q * (q + 1)


def refinement(enabled):
    if not enabled:
        return None, ()
    sys.path.insert(0, str(FRONT / "universal147"))
    import output_entropy

    cells = output_entropy.weights(rank)
    return cells, output_entropy.constraints(rank, extension, N, cells)


def locked(path, indices, low=0, high=L):
    if not indices or any(
        max(ORDERS[i]) == 1 or max(ORDERS[i]) > N - 8 for i in indices
    ):
        raise ValueError("A marked leaf and rank-eight omissions are required")
    case, _ = group_rows(N, M, 0, indices, True)
    known = [
        (conditional(i, 0), marked_masks(ORDERS[o])) for i, o in enumerate(indices)
    ]
    cells, mass = refinement(True)
    k = (M - 1) // 2 - N
    lower = [(rank.S(N), (4.48 * N * k + 462) / L**2)]
    lower.extend((rank.F(a), -4.48 * a / L**2) for a in range(3, N - 1))
    return write_conic_model(
        path,
        N,
        M,
        chain(case.values(), local(low, high), mass),
        mark_mixture=known,
        scalar_psd=True,
        resolved_outputs=cells,
        entropy_penalty=lower,
    )
