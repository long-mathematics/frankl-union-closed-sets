"""Bound four-set products with residual ranks, marked ranks and order selectors."""

from pathlib import Path
import sys

FRONT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(FRONT / "universal143/next-zero18"))
from model import N, M, L, conditional, export, extension, rank, screen


def interval_rows(indices, low, high):
    for i in range(len(indices)):
        for sign, bound in ((1, high), (-1, low)):
            yield [(conditional(i, 4), sign), (conditional(i, 0), -sign * bound)], 0
    for b in range(8, N + 1):
        pairs = [(rank.W(4, b, u), 1) for u in extension.union_sizes(N, 4, b)]
        for sign, bound in ((1, high), (-1, low)):
            yield [(key, sign) for key, _ in pairs] + [(rank.S(b), -sign * bound)], 0
    pairs = [rank.k(4, 4, u) for u in extension.union_sizes(N, 4, 4)]
    yield [(v, 1) for v in pairs] + [(rank.F(4), -low - high)], -low * high
    for x in range(low, high):
        yield [(v, -1) for v in pairs] + [(rank.F(4), 2 * x + 1)], x * (x + 1)


def write_model(path, indices, low, high):
    return export(path, indices, low, high, extras=interval_rows(indices, low, high))
