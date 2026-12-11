"""Export the two order groups for 19 points and 145 members with no triples."""
from itertools import chain
from pathlib import Path
import sys

from comparable import gain

HERE = Path(__file__).resolve().parent
FRONT = HERE.parents[1]
sys.path[:0] = [str(FRONT / "sixteen149"), str(FRONT / "sixteen151/structure"), str(HERE.parent)]
from local import extension, group_rows, local_rows, rank, write_conic_model
from export import conditional
from leaf_cubes import rows as leaf_rows
from packing import screen
from star_orders import marked_masks, partitions
from output_entropy import constraints, weights
from output_profiles import hull_rows

N, M = 19, 145
L = M - N - 2
K = (M - 1) // 2 - N
ORDERS = list(partitions(N, N - 3))


def count_rows(indices, n, residual, low=0, high=None):
    """Integral interval for the four-set count and its product bounds."""
    if high is None:
        high = residual
    if not 0 <= low <= high <= residual:
        raise ValueError("Four-set count outside the residual range")
    for sign, bound in ((1, high), (-1, low)):
        yield [(rank.F(4), sign)], sign * bound
        for a in range(3, n - 1):
            pairs = [(rank.k(a, 4, u), sign) for u in extension.union_sizes(n, a, 4)]
            yield pairs + [(rank.F(a), -sign * bound)], 0
    for i in range(len(indices)):
        for sign, bound in ((1, high), (-1, low)):
            yield [(conditional(i, 4), sign), (conditional(i, 0), -sign * bound)], 0
    for b in range(8, n + 1):
        for sign, bound in ((1, high), (-1, low)):
            pairs = [(rank.W(4, b, u), sign) for u in extension.union_sizes(n, 4, b)]
            yield pairs + [(rank.S(b), -sign * bound)], 0
    pairs = [rank.k(4, 4, u) for u in extension.union_sizes(n, 4, 4)]
    yield [(v, 1) for v in pairs] + [(rank.F(4), -low - high)], -low * high
    for j in range(low, high):
        yield [(v, -1) for v in pairs] + [(rank.F(4), 2 * j + 1)], j * (j + 1)


def export(path, indices, *, n=N, members=M, low=0, high=None):
    residual = members - n - 2
    k = (members - 1) // 2 - n
    orders = list(partitions(n, n - 3))
    if not indices or indices != sorted(set(indices)) or min(indices) < 0 or max(indices) >= len(orders):
        raise ValueError("Expected sorted, distinct eligible order indices")
    if any(max(orders[i]) > n - 8 for i in indices):
        raise ValueError("The output profiles require all marks to have size at least eight")
    comparable = all(max(orders[i]) > 1 for i in indices)
    improvement = gain(n, members) if comparable else 0
    base, _ = group_rows(n, members, 0, indices, True)
    marks = [(conditional(j, 0), marked_masks(orders[i])) for j, i in enumerate(indices)]
    cells = weights(rank)
    penalty = [(rank.S(n), (4.48 * n * k + improvement) / residual**2)]
    penalty.extend((rank.F(a), -4.48 * a / residual**2) for a in range(3, n - 1))
    rows = chain(base.values(), local_rows(), hull_rows(rank),
                 leaf_rows(rank, extension.caps(n, 0), n, members, range(4, 8)),
                 count_rows(indices, n, residual, low, high), constraints(rank, extension, n, cells))
    return write_conic_model(path, n, members, rows, mark_mixture=marks, scalar_psd=True,
                             resolved_outputs=cells, entropy_penalty=penalty)
