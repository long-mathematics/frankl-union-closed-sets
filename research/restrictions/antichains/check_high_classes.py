"""Exact entropy comparisons for Sections 14–15 of frankl-antichains.tex, Python 3.10+."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import lcm, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def triples():
    # Each label is a subset of the three vertices, encoded by its bit mask.
    cases = [
        ([1, 2, 4], [F(8, 9)]*3),
        ([3, 1, 2, 4], [F(5, 8)]*3 + [F(3, 4)]),
        ([3, 6, 1, 4], [F(3, 4)]*2 + [F(1, 2)]*2),
        ([3, 5, 6], [F(2, 3)]*3),
    ]
    count = 0
    for labels, weights in cases:
        for keep in range(1 << len(labels)):
            indices = [j for j in range(len(labels)) if keep >> j & 1]
            n = len({tuple(bool(labels[j] & x) for j in indices)
                     for x in range(1, 8)})
            z = sum((weights[j] for j in indices), F())
            assert n**z.denominator >= 2**z.numerator
            count += 1
    print("Triple subfamilies checked", count)


def multiplicity_product(labels, size):
    counts = Counter(tuple(bool(x & label) for label in labels)
                     for x in range(1, size+1))
    return prod(n**n for n in counts.values())


def graph_check(r, target):
    vertices = [1 << j for j in range(r)]
    edges = [u | v for u, v in combinations(vertices, 2)]
    size = (1 << r)-1
    scale = lcm(1 << r, target.denominator)
    weights = [scale >> r, scale//4 - (scale >> r), scale//4]
    power = int(scale * target)
    rhs = (size**size)**sum(weights)
    for mask in range(1 << len(edges)):
        E = [edge for j, edge in enumerate(edges) if mask >> j & 1]
        degrees = [sum(bool(v & edge) for edge in E) for v in vertices]
        I = E + [v for v, d in zip(vertices, degrees) if d == 0]
        J = I + [v for v, d in zip(vertices, degrees) if d == 1]
        de = multiplicity_product(E, size)
        di = de if E == I else multiplicity_product(I, size)
        dj = di if I == J else multiplicity_product(J, size)
        lhs = prod(x**w for x, w in zip([de, di, dj], weights))
        assert (lhs << (power * size)) <= rhs, (r, mask)
    print("Vertices", r, "graphs", 1 << len(edges), "lower bound", target)


if __name__ == "__main__":
    triples()
    for r, target in [(4, F(5, 4)), (5, F(33, 20)), (6, F(39, 20))]:
        graph_check(r, target)
