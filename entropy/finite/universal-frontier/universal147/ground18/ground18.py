"""Group models for normalized triple-free families on 18 points with 145 members."""

from itertools import chain
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parents[1] / "universal143/next-zero18")]
import model as base
from output_entropy import constraints, weights
from model import N, ORDERS, rank, extension

M = 145
L = M - N - 2
K = (M - 1) // 2 - N
LOCKED_GAIN = 445


def export(path, ids, *, select_leaf=False):
    """Build a single all-four-count input, with the reserved leaf selected per order when needed."""
    if not ids or sorted(set(ids)) != ids or min(ids) < 0 or max(ids) >= len(ORDERS):
        raise ValueError("Expected a nonempty list of distinct sorted order indices")
    if any(max(ORDERS[i]) > N - 8 for i in ids):
        raise ValueError(
            "Marks smaller than eight require different local output counts"
        )
    if not select_leaf and any(max(ORDERS[i]) == 1 for i in ids):
        raise ValueError("An unconditional reserved leaf requires a nontrivial star")
    case, _ = base.group_rows(N, M, 0, ids, True)
    marks = [
        (base.conditional(j, 0), base.marked_masks(ORDERS[i]))
        for j, i in enumerate(ids)
    ]
    cells = weights(rank)
    # S(N) is the single top mark. All penalties are in normalized entropy units.
    constant = 4.48 * N * K + (0 if select_leaf else LOCKED_GAIN)
    penalty = [(rank.S(N), constant / L**2)]
    penalty.extend((rank.F(a), -4.48 * a / L**2) for a in range(3, N - 1))
    if select_leaf:
        penalty.extend(
            (base.conditional(j, 0), LOCKED_GAIN / L**2)
            for j, i in enumerate(ids)
            if max(ORDERS[i]) > 1
        )
    rows = chain(
        case.values(),
        base.local_rows(),
        base.hull_rows(rank),
        base.leaf_rows(rank, extension.caps(N, 0), N, M, range(4, 8)),
        base.count_rows(0, L, M),
        constraints(rank, extension, N, cells),
    )
    return base.write_conic_model(
        path,
        N,
        M,
        rows,
        mark_mixture=marks,
        scalar_psd=True,
        resolved_outputs=cells,
        entropy_penalty=penalty,
    )
