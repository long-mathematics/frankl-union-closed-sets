#!/usr/bin/env python3
"""Finite examples and diagnostic numerical values; no universal search."""
from fractions import Fraction
from math import comb, log, sqrt
from collections import Counter


def closure(rows, op):
    rows = set(rows)
    while True:
        new = rows | {op(a, b) for a in rows for b in rows}
        if new == rows:
            return rows
        rows = new


def degrees(rows, n):
    return [sum((a >> i) & 1 for a in rows) for i in range(n)]


def determinant_example():
    k, b = 6, 4
    n = k * b
    top = (1 << n) - 1
    blocks = [((1 << b) - 1) << (b * i) for i in range(k)]
    rows = {sum(blocks[i] for i in range(k) if a >> i & 1)
            for a in range(1 << k)} | {top ^ (1 << i) for i in range(n)}
    assert closure(rows, int.__or__) == rows
    m = len(rows)
    assert (m, degrees(rows, n)) == (88, [55] * n)
    left, right = Fraction(1), 1
    ent, det = 0.0, 0.0
    for a in sorted(rows):
        fibers = Counter(a | b for b in rows)
        mu = {}
        for d in sorted(fibers):
            mu[d] = 1 if d == a else -sum(v for c, v in mu.items() if c & d == c)
        ka = sum(Fraction(mu[d] ** 2, size) for d, size in fibers.items())
        assert ka > 0
        left *= (m / ka) ** m
        for size in fibers.values():
            right *= size ** (2 * size)
        ent += log(m) - sum(v * log(v) for v in fibers.values()) / m
        det += log(float(m * ka)) / 2
    assert left > right  # Exact sign of the failed entropy inequality.
    print(f'determinant: m={m}, n={n}, d=55, E={(ent-det)/m:.12f}; exact sign positive')


def deletion_example():
    n = 10
    top = (1 << n) - 1
    seed = (1, 2, 4, 7, 9)
    h = closure({0, top} | {1 << i for i in range(n)} |
                {sum(1 << ((j + i) % n) for j in seed) for i in range(n)}, int.__and__)
    f = {top ^ a for a in h}
    assert closure(f, int.__or__) == f
    assert len(f) == 42 and degrees(f, n) == [29] * n
    for i in range(n):
        bit = 1 << i
        j = (i + 3) % n
        edges = [a for a in f if not a & bit and a | bit in f]
        assert len(edges) == 5 and sum(not (a >> j & 1) for a in edges) == 3
        projected = {a & ~bit for a in f}
        assert len(projected) == 37 and degrees(projected, n)[j] == 27
        assert Fraction(27, 37) > Fraction(29, 42)
    print('deletion: m=42, n=10, d=29; all ten projections increase maximum frequency')


def small_faces():
    # Every nonempty union-closed family on three labeled coordinates.
    checked = 0
    for mask in range(1, 1 << 8):
        f = {a for a in range(8) if mask >> a & 1}
        if closure(f, int.__or__) != f:
            continue
        for t in f:
            for d in range(8):
                if d & t != d:
                    continue
                face = {t ^ s for s in range(8) if s & d == s}
                if not face <= f:
                    continue
                for x in f:
                    missing = d & ~x
                    assert {x | a for a in face} == {x | t ^ s for s in range(8) if s & missing == s}
                    checked += 1
    print(f'face transport: {checked} finite instances')


def diagnostics():
    g = sqrt(5) - 2
    for b in range(2, 11):
        B = 2**b / b
        c = 1 + B + (1 + sqrt(1 + 4*g*B)) / (2*g)
        print(f'face dimension {b}: conditional coefficient {c:.9f}')
    p = 0.4
    h = -p*log(p)-(1-p)*log(1-p)
    c = max(log(2)/-log(p), log(2)/(-2*log(1-p)))
    print(f'coupling threshold at p=0.4: {(log(2)-h)/(2*c-1):.12f} nats')


if __name__ == '__main__':
    determinant_example()
    deletion_example()
    small_faces()
    diagnostics()
