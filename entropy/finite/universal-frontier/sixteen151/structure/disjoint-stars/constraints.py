"""Add the marked rows and incidences forced by the two exterior star partitions."""

from collections import Counter, defaultdict
from itertools import chain
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
CUBE = HERE.parents[1] / "one-triple/disjoint-cube"
sys.path.insert(0, str(CUBE))
from cube import C, eq, rank, rows as cube_rows
from star_orders import partitions


def star_rows(n, m, r):
    """Use the partition of B and the partition of the exterior outside B and T."""
    c = n - 3 - r
    if not ((n == 15 and m == 153 or 17 <= n <= 21 and m in (145, 147, 149)) and 8 <= r <= n - 3):
        raise ValueError("Outside the high-size unique-triple cases")
    inside = [p for p in partitions(r, r - 7) if len(p) >= 5]
    outside = list(partitions(c, c))
    weighted = defaultdict(list)
    incidence = []
    for side, shapes in (("inside", inside), ("outside", outside)):
        selectors = []
        for i, shape in enumerate(shapes):
            selector = ("star-part", side, i)
            selectors.append((selector, 1))
            marked_types = Counter()
            for size in shape:
                for omitted, multiplicity in ((size, 1), (1, size - 1)):
                    if not multiplicity:
                        continue
                    cell = (
                        (r - omitted, c, 3) if side == "inside" else (r, c - omitted, 3)
                    )
                    marked_types[cell] += multiplicity
            for cell, count in marked_types.items():
                weighted[cell].append((selector, -count))
            if side == "inside":
                incidence.append((selector, -(r - len(shape))))
            elif len(shape) == 1:
                incidence.append((selector, -r))
        yield from eq(selectors, 1)
    # Three one-point omissions cut T, and the top is the remaining fixed mark.
    for i in range(r + 1):
        for j in range(c + 1):
            for h in (2, 3):
                if i + j + h < 8 or (h == 2 and (i, j) != (r, c)):
                    continue
                top = (i, j) == (r, c)
                rhs = (3 if h == 2 else 1) if top else 0
                yield from eq(
                    [(("cube-row", "M", i, j, h), 1), *weighted[i, j, h]], rhs
                )
    maxstar = max(r - 7, c, 1)
    for b in range(8, n - maxstar):
        yield [(rank.S(b), 1)], 0

    # For C nonempty, at most one ordinary mark is contained in B ∪ T.
    # Per-point degree bound summed over the r points in B.
    if c:
        pure = [(("cube-row", "R", a, 0, 0), 2 * a) for a in range(4, r + 1)]
        yield pure + incidence, r * ((m - 1) // 2 - 6 - n)

    # Each guaranteed residual cube row produces an actual ordered pair with every
    # ordinary mark. These are lower bounds on the original W, not the cube Gram W.
    for p in range(3):
        if p == 2 and c == 0:
            continue
        a = r + p
        partners = defaultdict(Counter)
        for i, j, h in set(weighted) | {(r, c, 2), (r, c, 3)}:
            b = i + j + h
            if b < 8:
                continue
            for k in range(min(h, p) + 1):
                multiplicity = C(h, k) * C(3 - h, p - k)
                if multiplicity:
                    partners[b, r + j + h + p - k][("cube-row", "M", i, j, h)] += (
                        multiplicity
                    )
        for (b, u), terms in sorted(partners.items()):
            key = ("ordinary", a, b, u) if r <= b <= r + 3 else rank.W(a, b, u)
            yield [*sorted(terms.items()), (key, -1)], 0


def rows(n, m, r):
    return chain(cube_rows(n, m, r), star_rows(n, m, r))
