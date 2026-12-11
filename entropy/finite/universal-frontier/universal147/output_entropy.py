"""Entropy contributions from the actual union preimages of small triple-free outputs."""

from pathlib import Path
import sys

FRONT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(FRONT / "sixteen149/one-triple"))
from output_profiles import saved


def weights(rank):
    """Map each output rank to its profile variables and ordered residual-pair counts."""
    cells = {4: [(rank.F(4), 1)]}
    for u, table in saved().items():
        terms = []
        for i, (triple, fours, fives, _, _, pairs44, pairs45, pairs55) in enumerate(
            table
        ):
            if triple:
                continue
            count = 1 + 2 * (fours + fives) + pairs44 + 2 * pairs45 + pairs55
            terms.append((("u-local", u, i), count))
        cells[u] = terms
    return cells


def constraints(rank, extension, n, cells):
    """Both encodings count all ordered residual pairs with the specified union rank."""
    for u, terms in cells.items():
        pairs = [
            (rank.k(a, b, u), 1)
            for a in range(4, u + 1)
            for b in range(4, u + 1)
            if u in extension.union_sizes(n, a, b)
        ]
        row = pairs + [(key, -w) for key, w in terms]
        yield row, 0
        yield [(key, -w) for key, w in row], 0
