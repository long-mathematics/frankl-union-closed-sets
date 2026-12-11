"""Bound the number of full incidence columns above a given degree in a minimum failure."""
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import chain
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
FRONT = HERE.parents[2]
sys.path.insert(0, str(HERE.parents[1]))
spec = spec_from_file_location("order_moments", FRONT / "universal143/order-moments/model.py")
mom = module_from_spec(spec)
spec.loader.exec_module(mom)
from output_entropy import constraints, weights

M = 149
T = (M - 1) // 2


@cache
def extra(n, cap, exceptions=1, *, reserve_pair=False):
    residual = M - n - 2
    rank = mom.rank
    # Centers occur in n marks. Leaves occur in n-1, and their residual
    # degree is at least four below the common ceiling.
    deficit = min(T - cap, max(4, T - cap - 1))
    entropy = rank.logs(residual)[0] - exceptions * rank.logs(2)[1]
    if reserve_pair:
        entropy -= rank.logs(3)[1]
    numerator = 16180339 * deficit * residual * max(0, entropy)
    charged = (448 * deficit * (n - exceptions) * rank.LOG + 99) // 100
    return (numerator // 10**7 - charged) // rank.LOG


def full_incidences(rows, n, cap, exceptions):
    incidences = [(mom.rank.F(a), a) for a in range(4, n - 1)]
    total = incidences + [(mom.rank.S(b), b) for b in range(8, n + 1)]
    rows.add(total, "degree-total", bb=exceptions * T + (n - exceptions) * cap)
    return incidences


def penalty(n, gain, incidences):
    residual = M - n - 2
    k = T - n
    terms = [(mom.rank.S(n), (4.48 * n * k + gain) / residual**2)]
    terms.extend((key, -4.48 * a / residual**2) for key, a in incidences)
    return terms


def export(path, n, cap, exceptions=1):
    if n not in range(17, 21) or cap not in range(67, 74) or not 1 <= exceptions < n:
        raise ValueError("Unexpected parameters for the 149-member degree test")
    rows = mom.order_rows(n, M)
    incidences = full_incidences(rows, n, cap, exceptions)
    if exceptions == 1:
        edges = [(mom.rank.k(a, a + 1, a + 1), -1) for a in range(4, n - 2)]
        rows.add(edges, "runner-edges", bb=-(2 * (n - 1) + M - 2 * cap + 1))
    cells = weights(mom.rank)
    additional = chain(mom.local_rows(), mom.hull_rows(mom.rank),
                       mom.leaf_rows(mom.rank, mom.extension.caps(n, 0), n, M, range(4, 8)),
                       constraints(mom.rank, mom.extension, n, cells))
    return mom.write_conic_model(
        path, n, M, chain(rows.values(), additional), mark_moments=lambda ell: mom.gram_layers(n, ell),
        scalar_psd=True, resolved_outputs=cells, entropy_penalty=penalty(n, extra(n, cap, exceptions), incidences),
    )


def grouped(path, n, cap, exceptions, indices, *, use_pair=False):
    """Use the actual marked products in a group of post-packing star orders."""
    sys.path.insert(0, str(FRONT / "universal147/ground19"))
    import ground19 as g
    if n not in range(17, 21) or cap not in range(67, 74) or not 1 <= exceptions < n:
        raise ValueError("Unexpected parameters for the 149-member degree test")
    residual = M - n - 2
    orders = list(g.partitions(n, n - 3))
    rows, _ = g.group_rows(n, M, 0, indices, True)
    incidences = full_incidences(rows, n, cap, exceptions)
    cells = weights(g.rank)
    additional = chain(g.local_rows(), g.hull_rows(g.rank),
                       g.leaf_rows(g.rank, g.extension.caps(n, 0), n, M, range(4, 8)),
                       g.count_rows(indices, n, residual), constraints(g.rank, g.extension, n, cells))
    gain = extra(n, cap, exceptions)
    if use_pair:
        if not all(max(orders[o]) > 1 for o in indices):
            raise ValueError("The two reserved coordinates must be a comparable pair")
        remaining = extra(n, cap, exceptions, reserve_pair=True)
        gain = max(gain, g.gain(n, M) + max(0, remaining))
    marks = [(g.conditional(i, 0), g.marked_masks(orders[o])) for i, o in enumerate(indices)]
    return g.write_conic_model(
        path, n, M, chain(rows.values(), additional), mark_mixture=marks, scalar_psd=True,
        resolved_outputs=cells, entropy_penalty=penalty(n, gain, incidences),
    )
