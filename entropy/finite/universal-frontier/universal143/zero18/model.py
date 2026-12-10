"""The triple-free normalized 18-point, 141-member models."""

from collections import Counter
from functools import cache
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
from star_orders import marked_masks, partitions, profiles, center_mask
from conic_orbits import orbit_rows

N, M = 18, 141
L = M - N - 2
ORDERS = list(partitions(N, N - 3))


def count_rows(qlo, qhi):
    if not 0 <= qlo <= qhi <= L:
        raise ValueError("Bad four-count interval")
    for sign, bound in ((1, qhi), (-1, qlo)):
        yield [(rank.F(4), sign)], sign * bound
        for a in range(3, N - 1):
            yield (
                [(rank.k(a, 4, u), sign) for u in extension.union_sizes(N, a, 4)]
                + [(rank.F(a), -sign * bound)],
                0,
            )


@cache
def common():
    caps = extension.caps(N, 0)
    return [*local_rows(), *leaf_rows(rank, caps, N, M, range(4, 8))]


def export(path, indices=None, low=0, high=L, fixed=False):
    if indices is None:
        src = extension.model(N, M, 0, ())
        for b in range(3, 8):
            src.eq([(rank.S(b), 1)], "invalid-mark", b)
        for a in range(3, N - 1):
            inner = [
                (rank.W(a, b, u), u - b - 1)
                for b in range(3, N)
                for u in extension.union_sizes(N, a, b)
                if u > b + 1
            ]
            src.add(inner + [(rank.F(a), 3 - a)], "three-stars", a)
        known = [(1 << N) - 1]
        sr = src.values()
    elif fixed:
        if len(indices) != 1:
            raise ValueError("Specify one fixed order")
        parts = ORDERS[indices[0]]
        src = extension.model(N, M, 0, ())
        known = marked_masks(parts)
        byrank = Counter(t.bit_count() for t in known)
        for b in range(3, N + 1):
            src.eq([(rank.S(b), 1)], "mark-count", b, bb=byrank[b])
        populations = list(profiles(parts))
        centers = center_mask(parts)
        forced = [
            ([(("orbit", s), 1)], 0)
            for s, w in populations
            if 4 <= s.bit_count() <= N - 2
            and s not in known
            and (s & centers).bit_count() < 3
        ]
        sr = chain(
            src.values(),
            forced,
            (
                row
                for _, row in orbit_rows(
                    parts,
                    rank,
                    extension.union_sizes,
                    4,
                    members=M,
                    populations=populations,
                )
            ),
        )
    else:
        src, known = group_rows(N, M, 0, indices, True)
        sr = src.values()
    return write_conic_model(
        path,
        N,
        M,
        chain(sr, common(), count_rows(low, high)),
        mark_masks=known,
        scalar_psd=True,
    )


def mixture(path, indices, low=0, high=L, n=N, m=M):
    """Use all marked ranks, conditional on the shared group selectors."""
    from export import conditional

    sys.path.insert(0, str(FRONT / "sixteen149/one-triple"))
    from output_profiles import hull_rows

    shapes = list(partitions(n, n - 3))
    src, _ = group_rows(n, m, 0, indices, True)
    own = [(conditional(i, 0), marked_masks(shapes[k])) for i, k in enumerate(indices)]
    extra = chain(
        local_rows(),
        hull_rows(rank),
        leaf_rows(rank, extension.caps(n, 0), n, m, range(4, 8)),
    )
    if n == N and m == M:
        extra = chain(extra, count_rows(low, high))
    return write_conic_model(
        path, n, m, chain(src.values(), extra), mark_mixture=own, scalar_psd=True
    )
