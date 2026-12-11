"""Condition a one-triple family on its maximal member disjoint from the triple."""

from collections import defaultdict
from functools import cache
from math import comb
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from groups import (
    rank,
    local_rows,
    count_rows,
    fiber_rows,
    hull_rows,
    write_conic_model,
)
from local import extension


def eq(terms, rhs=0):
    yield terms, rhs
    yield [(k, -v) for k, v in terms], -rhs


def C(a, b):
    return comb(a, b) if 0 <= b <= a else 0


@cache
def ordinary_rows(n, m):
    base = extension.model(n, m, 1, ())
    for a in range(3, 8):
        base.add([(rank.S(a), 1)], "no-small-marks", a)
    base.add([(rank.S(n - 1), -1)], "three-coatoms", bb=-3)
    base.eq([(rank.S(n), 1)], "top", bb=1)

    def all_rows():
        yield from base.values()
        yield from local_rows()
        if n == 16:
            yield from count_rows(4, 0, m - 18)
        yield from fiber_rows(n)
        yield from hull_rows(rank)
        for b in range(8, n + 1):
            for u in extension.union_sizes(n, 3, b):
                terms = [(rank.W(3, b, u), 1)]
                if b == u:
                    terms.append((rank.S(b), -1))
                yield from eq(
                    terms, 3 * (b == n - 1 and u == n) - 3 * (b == u == n - 1)
                )

    return list(all_rows())


def cube_rows(n, m, r):
    """Project residual and ordinary marked rows by overlap with B, its exterior, and T."""
    c = n - 3 - r

    def counts(i, j, h, kind):
        a = i + j + h
        if kind == "R" and 3 <= a <= n - 2 and (a >= 4 or h == 3):
            return [(("cube-row", kind, i, j, h), 1)]
        if kind == "M" and 8 <= a <= n and (h == 3 or (h == 2 and i == r and j == c)):
            return [(("cube-row", kind, i, j, h), 1)]
        return []

    types = [
        (i, j, h)
        for i in range(r + 1)
        for j in range(c + 1)
        for h in range(4)
        if not (h == 0 and j > 0)
    ]

    def terms(i, j, h):
        return counts(i, j, h, "R") + counts(i, j, h, "M")

    def weighted(coefficient, kind=None):
        result = []
        for i, j, h in types:
            weight = coefficient(i, j, h)
            if weight:
                variables = terms(i, j, h) if kind is None else counts(i, j, h, kind)
                result.extend((key, weight) for key, _ in variables)
        return result

    def mult(terms, coef):
        return [(key, coef * v) for key, v in terms]

    for a in range(3, n + 1):
        for h in range(4):
            if a < h or a - h > n - 3:
                continue
            u = a + 3 - h
            if a <= n - 2:
                yield from eq(
                    weighted(lambda i, j, s: int(i + j + s == a and s == h), "R")
                    + [(rank.k(a, 3, u), -1)]
                )
            yield from eq(
                weighted(lambda i, j, s: int(i + j + s == a and s == h), "M")
                + [(("ordinary", 3, a, u) if r <= a <= r + 3 else rank.W(3, a, u), -1)]
            )
    for i, j, h in types:
        pop = terms(i, j, h)
        yield pop, comb(r, i) * comb(c, j) * comb(3, h)
        # The forced cube already accounts for unions of the empty row with its anchors.
        if (i, j) == (r, 0):
            yield from eq(pop, comb(3, h))
        if i + j and h < 3:
            yield pop + mult(terms(i, j, 3), -comb(3, h)), 0
        for g in range(h, 4):
            yield (
                mult(pop, comb(3, g)) + mult(terms(r, j, g), -comb(r, i) * comb(3, h)),
                0,
            )
        if h == 1:
            for z in (1, 2):
                yield (
                    mult(pop, z)
                    + mult(terms(i, j, 2), -1)
                    + mult(terms(i, j, 3), -comb(z + 1, 2)),
                    0,
                )
    for which, budget in ((0, r), (1, c), (2, 3)):
        yield weighted(lambda i, j, h: (i, j, h)[which]), budget * ((m - 1) // 2)
    yield weighted(lambda i, j, h: (i - r) if j == h == 0 and i else 0), -14 * r
    yield weighted(lambda i, j, h: -1 if j == h == 0 and i else 0), -29
    for a, table in extension.caps(n, 1).items():
        if 3 <= a <= r:
            yield terms(a, 0, 0), table[r]
    yield from eq([(("cube", r), 1)], 1)
    # Project each residual row against each layer of the forced eight-set cube.
    pair = defaultdict(list)
    for i, j, h in types:
        for key, _ in counts(i, j, h, "R"):
            a = i + j + h
            for p in range(4):
                for k in range(min(h, p) + 1):
                    cnt = C(h, k) * C(3 - h, p - k)
                    if cnt:
                        pair[a, r + p, r + j + h + p - k].append((key, cnt))
    for a in range(3, n - 1):
        for b in range(r, r + 4):
            for u in extension.union_sizes(n, a, b):
                var = rank.W(a, b, u)
                yield from eq(pair[a, b, u] + [(var, -1)])
                # For p=0,1 and non-coatom p=2 the cube rows are necessarily residual,
                # since all marked rows contain T, except its three one-point omissions.
                guaranteed_R = b in (r, r + 1) or (b == r + 2 and r < n - 3)
                if guaranteed_R:
                    yield [(var, 1), (rank.k(a, b, u), -1)], 0
                elif b >= n - 1:
                    yield [(var, 1), (("ordinary", a, b, u), -1)], 0
                else:
                    yield (
                        [(var, 1), (rank.k(a, b, u), -1), (("ordinary", a, b, u), -1)],
                        0,
                    )
    for a in range(r, min(n - 2, r + 2) + 1):
        if a == r + 2 and r == n - 3:
            continue
        for b in range(a, min(n - 2, r + 2) + 1):
            if b == r + 2 and r == n - 3:
                continue
            for u in extension.union_sizes(n, a, b):
                k = a + b - r - u
                cross = C(3, a - r) * C(a - r, k) * C(3 - (a - r), b - r - k)
                yield (
                    [(rank.W(a, b, u), 1), (rank.W(b, a, u), 1), (rank.k(a, b, u), -1)],
                    cross,
                )


def rows(n, m, r):
    if (
        not (
            (n == 15 and m == 153)
            or n == 16 and m in (143, 145, 147, 149)
            or 17 <= n <= 20 and m in (141, 143, 145, 147, 149)
            or n == 21 and m == 149
        )
        or not 8 <= r <= n - 3
    ):
        raise ValueError("Outside the verified scope")
    for terms, rhs in ordinary_rows(n, m):
        yield (
            [
                (
                    ("ordinary", *key[1:])
                    if key[0] == "w" and r <= key[2] <= r + 3
                    else key,
                    v,
                )
                for key, v in terms
            ],
            rhs,
        )
    yield from cube_rows(n, m, r)


def export(path, n, m, r):
    mask = (1 << r) - 1
    anchors = [mask | (p << r) for p in range(8)]
    return write_conic_model(
        path, n, m, rows(n, m, r), mark_masks=anchors, scalar_psd=True
    )


if __name__ == "__main__":
    import argparse
    import json

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("points", type=int)
    parser.add_argument("members", type=int)
    parser.add_argument("base", type=int)
    args = parser.parse_args()
    print(json.dumps(export(args.output, args.points, args.members, args.base)))
