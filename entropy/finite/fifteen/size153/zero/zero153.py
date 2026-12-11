"""A necessary conic relaxation of fifteen-point triple-free families with 153 members."""

from itertools import chain
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
FRONT = HERE.parents[2] / "universal-frontier"
sys.path[:0] = [
    str(FRONT / "universal143/next-zero18"),
    str(FRONT / "universal147/ground18"),
    str(FRONT / "universal147"),
]
import model as shared
from entropy_gain import gain
from output_entropy import weights, constraints
from star_orders import partitions, marked_masks
from model import extension, rank

N, M = 15, 153
L = M - N - 2
K = (M - 1) // 2 - N
ORDERS = list(partitions(N, N - 3))


def inventory():
    return [i for i, p in enumerate(ORDERS) if max(p) <= N - 8]


def count_rows(ids, lo, hi):
    for c, q in ((1, hi), (-1, lo)):
        yield [(rank.F(4), c)], c * q
        for a in range(3, N - 1):
            yield (
                [(rank.k(a, 4, u), c) for u in extension.union_sizes(N, a, 4)]
                + [(rank.F(a), -c * q)],
                0,
            )
        for j in range(len(ids)):
            yield [(shared.conditional(j, 4), c), (shared.conditional(j, 0), -c * q)], 0


def export(path, ids, lo=0, hi=L):
    if (
        not ids
        or ids != sorted(set(ids))
        or not (0 <= lo <= hi <= L)
        or not set(ids) <= set(inventory())
    ):
        raise ValueError("Invalid orders or four-count interval")
    case, _ = shared.group_rows(N, M, 0, ids, True)
    case.add(
        [(v, -1) for a in range(3, 7) for v in (rank.F(a), rank.S(a))],
        "rank-six-floor",
        bb=-55,
    )
    marks = [
        (shared.conditional(j, 0), marked_masks(ORDERS[i])) for j, i in enumerate(ids)
    ]
    cells = weights(rank)
    penalty = [(rank.S(N), 4.48 * N * K / L**2)]
    penalty.extend((rank.F(a), -4.48 * a / L**2) for a in range(3, N - 1))
    penalty.extend(
        (shared.conditional(j, 0), gain(N, M) / L**2)
        for j, i in enumerate(ids)
        if max(ORDERS[i]) > 1
    )
    rows = chain(
        case.values(),
        shared.local_rows(),
        shared.hull_rows(rank),
        shared.leaf_rows(rank, extension.caps(N, 0), N, M, range(4, 8)),
        count_rows(ids, lo, hi),
        constraints(rank, extension, N, cells),
    )
    return shared.write_conic_model(
        path,
        N,
        M,
        rows,
        mark_mixture=marks,
        scalar_psd=True,
        resolved_outputs=cells,
        entropy_penalty=penalty,
    )
