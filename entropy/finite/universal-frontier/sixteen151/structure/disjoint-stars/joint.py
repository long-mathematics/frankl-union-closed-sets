"""Bilinear forms for the residual, cube and ordinary marked layers when B is the full exterior."""

from collections import Counter
from functools import cache
from constraints import rank, partitions
from star_orders import marked_masks


@cache
def gram_entries(n, r, ell):
    if r != n - 3:
        raise ValueError("The joined marked model requires a full exterior")
    shapes = [p for p in partitions(r, r - 7) if len(p) >= 5]
    marks = [marked_masks((*shape, 1, 1, 1)) for shape in shapes]
    cube = [((1 << r) - 1) | (s << r) for s in range(8)]
    residual = list(range(max(3, ell), min(n - 2, n - ell) + 1))
    known = [("C", b) for b in range(max(r, ell), min(r + 3, n - ell) + 1)]
    marked_ranks = sorted(
        {
            s.bit_count()
            for group in marks
            for s in group
            if ell <= s.bit_count() <= n - ell
        }
    )
    known += [("M", b) for b in marked_ranks]
    layers = [("R", a) for a in residual] + known
    catalogue = []
    for group in marks:
        masksets = {
            key: [
                v for v in (cube if key[0] == "C" else group) if v.bit_count() == key[1]
            ]
            for key in known
        }
        catalogue.append(masksets)

    def inner(left, right, group):
        _, a = left
        _, b = right
        return sum(
            rank.gram(n, a, b, (s | t).bit_count(), ell)
            for s in group[left]
            for t in group[right]
        )

    pairs = []
    for i, (kind, a) in enumerate(layers):
        for j, (prev, b) in enumerate(layers[: i + 1]):
            const = 0
            if prev == "R":
                terms = {}
                for u in range(max(a, b), min(a + b, n) + 1):
                    if kind == "R":
                        key = rank.k(a, b, u)
                    elif kind == "C" or not r <= a <= r + 3:
                        key = rank.W(b, a, u)
                    else:
                        key = ("ordinary", b, a, u)
                    terms[key] = rank.gram(n, a, b, u, ell)
            elif kind == prev == "C":
                terms = {}
                const = inner(layers[i], layers[j], catalogue[0])
            else:
                terms = {
                    ("star-part", "inside", idx): inner(layers[i], layers[j], group)
                    for idx, group in enumerate(catalogue)
                }
            pairs.append((i, j, terms, const))
    return [b for _, b in layers], pairs


def tangent(n, r, tag):
    _, ell, *weights = tag
    if (
        type(ell) is not int
        or not 0 <= ell <= n // 2
        or any(type(w) is not int for w in weights)
    ):
        raise ValueError("Invalid joint Gram weights")
    layers, table = gram_entries(n, r, ell)
    if len(weights) != len(layers):
        raise ValueError("Missing joint Gram weights")
    co = Counter()
    bound = 0
    for i, j, terms, const in table:
        q = (1 + (i != j)) * weights[i] * weights[j]
        for k, v in terms.items():
            co[k] -= q * v
        bound += q * const
    return list(co.items()), bound
