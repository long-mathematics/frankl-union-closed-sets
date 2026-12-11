"""Supply invariant orbit vectors of the star-order stabilizer in each harmonic degree."""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from math import sqrt
from model import N, L, rank, profiles
from conic_build import independent_layers, sparse_expr


def signature(parts, mask):
    """Each star remembers its center bit and the number of occupied leaves."""
    states = defaultdict(list)
    offset = 0
    for size in parts:
        state = (mask >> offset) & ((1 << size) - 1)
        states[size].append((state & 1, (state >> 1).bit_count()))
        offset += size
    return tuple(tuple(sorted(row)) for row in states.values())


@cache
def make(parts, ell):
    by_type = defaultdict(list)
    for bits in combinations(range(N), ell):
        mask = sum(1 << i for i in bits)
        by_type[signature(parts, mask)].append(mask)
    axes = list(by_type.values())
    products = {}
    for i, axis in enumerate(axes):
        s = axis[0]
        for j, other in enumerate(axes[: i + 1]):
            v = len(axis) * sum(
                rank.gram(N, ell, ell, (s | t).bit_count(), ell) for t in other
            )
            products[i, j] = products[j, i] = v
    active = independent_layers(list(range(len(axes))), products)
    values = defaultdict(list)
    for s, _ in profiles(parts):
        a = s.bit_count()
        if not max(4, ell) <= a <= min(N - 2, N - ell):
            continue
        norm_a = sqrt(rank.gram(N, a, a, a, ell) * L)
        for i in active:
            co = sum(rank.gram(N, a, ell, (s | t).bit_count(), ell) for t in axes[i])
            if co:
                values[a, i].append(
                    (("orbit", s), co / (sqrt(products[i, i]) * norm_a))
                )
    return active, products, values


def blocks(parts, highest):
    def add(model, x, index, ell, ranks, old):
        if not 1 <= ell <= highest:
            return
        import mosek.fusion as mf

        axes, products, values = make(parts, ell)
        if not axes:
            return
        dim = len(ranks)
        new = model.variable(f"I{ell}", mf.Domain.inPSDCone(dim + len(axes)))
        for i in range(dim):
            for j in range(i + 1):
                model.constraint(
                    mf.Expr.sub(new.index(i, j), old.index(i, j)),
                    mf.Domain.equalsTo(0.0),
                )
        for i, axis in enumerate(axes):
            for j, a in enumerate(ranks):
                term = sparse_expr(x, index, values[a, axis])
                model.constraint(
                    mf.Expr.sub(new.index(dim + i, j), term), mf.Domain.equalsTo(0.0)
                )
            for j, other in enumerate(axes[: i + 1]):
                v = products[axis, other] / sqrt(
                    products[axis, axis] * products[other, other]
                )
                model.constraint(new.index(dim + i, dim + j), mf.Domain.equalsTo(v))

    return add
