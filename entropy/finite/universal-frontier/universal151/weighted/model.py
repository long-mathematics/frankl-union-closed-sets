"""Entropy of the residual rows with weight two on the empty member."""
from functools import cache
from itertools import chain
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "universal147/ground19"))
import ground19 as g
from comparable import locked_base, rank

MEMBERS = 149
EMPTY_WEIGHT = 2


@cache
def split_cost(q, identified, edges):
    if edges == 1:
        assert identified >= 2
        return min((q - b) * rank.split(b, 2) for b in (2, min(q, identified)))
    bounds = (edges, min(q, identified + edges))
    return min((q - b) * ((edges - 1) * rank.split(1, 1) + rank.split(b - edges + 1, 1))
               for b in bounds)


def cell_base(n, residual, caps):
    """Forced-absence recurrence with a cap on each of the three reserved prefix cells."""
    q = (residual + n - 1) // 2
    edges = [0] * (residual + 1)
    for t in range(2, residual + 1):
        edges[t] = max(edges[v] + edges[t-v] + v for v in range(1, t//2 + 1))
    inf = 10**80

    @cache
    def available(s):
        # Maximize the sum of the cube-edge bounds over the three prefix cells.
        # The index in values is the total number of projected rows used.
        values = [0] + [-inf] * residual
        for cap in caps:
            cap = min(cap, 2**(s-2))
            following = [-inf] * (residual + 1)
            for prior, value in enumerate(values):
                if value >= 0:
                    for t in range(1, min(cap, residual-prior) + 1):
                        following[prior+t] = max(following[prior+t], value+edges[t])
            values = following
        return values

    @cache
    def best(s, j, prev):
        # s includes the two reserved bits, j counts identifications, and prev
        # is the edge count in the previously deleted direction.
        if j >= q:
            return 0
        if s <= 2 or residual - j > 2**s:
            return inf
        lo = max((prev+1)//2, (3*(n-s+1)+1)//2-j, 2 if j < 2 else 1)
        hi = min(residual-q, (residual-j)//2, available(s)[residual-j]//(s-2))
        return min((split_cost(q, j, d) + best(s-1, j+d, d) for d in range(lo, hi+1)),
                   default=inf)

    dp = best(n, 0, 2)
    assert 0 <= dp < inf
    return (16180339*q*residual*rank.logs(residual)[0] + 3819660*dp)//10**7


@cache
def score(n):
    if n not in (18, 19):
        raise ValueError("The archived weighted models use 18 and 19 points.")
    L = MEMBERS - n - 2
    k = MEMBERS//2 - n
    q = L-k
    N = L + EMPTY_WEIGHT
    locked = locked_base(n, L)
    previous = rank.entropy(n, L)
    values = []
    for a in range(6, k+1):
        for b in range(2, a-3):
            x = (N-a, a-b, b)
            y0 = x[0]**2
            y1 = (N-b)**2-y0
            y = (y0, y1, N**2-y0-y1)
            out = sum(v*rank.logs(N**2, v)[0] for v in y)
            inp = sum(v*rank.logs(N, v)[1] for v in x)
            # Bound the prefix output entropy below and both subtractions above.
            baseline = (1618034*(q+EMPTY_WEIGHT)*inp + 999999)//1000000
            charged = (448*(2*k-a-b)*rank.LOG + 99)//100
            gain = (out-baseline-charged+locked-previous)//rank.LOG
            values.append((gain, a, b))

    least = min(gain for gain, _, _ in values)
    # Above the last threshold no extra cell correction is needed. For each
    # lower bin use the largest cell capacities attained by any degree pair.
    limits = (least, least+50, least+140, least+320)
    bounds = [limits[-1]]
    for lo, hi in zip(limits, limits[1:]):
        selected = [(v,a,b) for v,a,b in values if lo <= v < hi]
        if selected:
            caps = tuple(max((L-a, a-b, b)[i] for _,a,b in selected) for i in range(3))
            improvement = (cell_base(n, L, caps)-locked)//rank.LOG
            bounds.append(min(v for v, _, _ in selected) + improvement)
    return min(bounds)


def eligible(n):
    admitted, packed = g.screen(n, MEMBERS, 0)
    orders = list(g.partitions(n, n-3))
    return sorted(i for i in set(admitted)-set(packed) if max(orders[i]) > 1)


def export(path, n):
    ids = eligible(n)
    residual = MEMBERS-n-2
    k = MEMBERS//2-n
    orders = list(g.partitions(n, n-3))
    base, _ = g.group_rows(n, MEMBERS, 0, ids, True)
    marks = [(g.conditional(j, 0), g.marked_masks(orders[i])) for j, i in enumerate(ids)]
    cells = g.weights(rank)
    penalty = [(rank.S(n), (4.48*n*k + score(n))/residual**2)]
    penalty.extend((rank.F(a), -4.48*a/residual**2) for a in range(3, n-1))
    rows = chain(base.values(), g.local_rows(), g.hull_rows(rank),
                 g.leaf_rows(rank, g.extension.caps(n, 0), n, MEMBERS, range(4, 8)),
                 g.count_rows(ids, n, residual), g.constraints(rank, g.extension, n, cells))
    return g.write_conic_model(path, n, MEMBERS, rows, mark_mixture=marks, scalar_psd=True,
                               resolved_outputs=cells, entropy_penalty=penalty, empty_weight=EMPTY_WEIGHT)
