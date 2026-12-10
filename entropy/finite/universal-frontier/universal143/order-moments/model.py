"""Triple-free conic model using mark counts and products without enumerating star orders."""

from collections import Counter, defaultdict
from itertools import chain
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
FRONT = HERE.parents[1]
sys.path[:0] = [
    str(HERE.parent / "zero18"),
    str(FRONT / "sixteen149/one-triple"),
    str(FRONT / "sixteen149"),
    str(FRONT / "sixteen151/structure"),
]
from local import extension, local_rows, rank, write_conic_model
from leaf_cubes import rows as leaf_rows
from mark_products import coefficients
from output_profiles import hull_rows


def moment(n, b, c):
    b, c = sorted((b, c))
    return rank.S(b) if c == n else ("mark-product", b, c)


def histogram_terms(n, b, c):
    for u, (both, left, right) in coefficients(n, b, c).items():
        terms = [(moment(n, b, c), both), (rank.S(b), left), (rank.S(c), right)]
        yield u, [(v, w) for v, w in terms if w]


def gram_layers(n, ell):
    layers = range(max(8, ell), n - ell + 1)
    products = defaultdict(Counter)
    for b in layers:
        for c in layers:
            for u, terms in histogram_terms(n, b, c):
                if u > b + c:
                    continue
                kernel = rank.gram(n, b, c, u, ell)
                for v, w in terms:
                    products[v][b, c] += w * kernel
    return list(layers), list(products.items())


def order_rows(n, m):
    rows = extension.model(n, m, 0, ())
    layers = range(8, n + 1)
    stars = range(8, n - 1)
    residual = range(3, n - 1)
    cap = {b: n // (n - b) for b in stars}
    cap.update({n - 1: n, n: 1})
    for b in range(3, 8):
        rows.eq([(rank.S(b), 1)], "small-mark", b)
    rows.add([(rank.S(b), n - b) for b in stars], "star-space", bb=n)
    for c in layers:
        rows.eq(
            [(moment(n, b, c), 1) for b in layers] + [(rank.S(c), -n - 1)], "column", c
        )
        rows.add(
            [(moment(n, b, c), n - b) for b in stars] + [(rank.S(c), -n)],
            "space-column",
            c,
        )
        for h in range(cap[c]):
            rows.add(
                [(moment(n, c, c), -1), (rank.S(c), 2 * h + 1)],
                "integer-square",
                c,
                h,
                bb=h * (h + 1),
            )
        for b in layers:
            bound = cap[b]
            if b in stars and c in stars and b != c:
                bound = c // (n - b)
            rows.add([(moment(n, b, c), 1), (rank.S(c), -bound)], "moment-cap", b, c)
            for u, terms in histogram_terms(n, b, c):
                if u > b + c:
                    rows.eq(terms, "impossible-union", b, c, u)
                else:
                    rows.add([(v, -w) for v, w in terms], "union-positivity", b, c, u)
    k = (m - 1) // 2 - n
    for a in residual:
        for b in layers:
            pairs = [(rank.W(a, b, u), 1) for u in extension.union_sizes(n, a, b)]
            rows.add(pairs + [(rank.F(a), -cap[b])], "rank-mark-cap", a, b)
        space = [
            (rank.W(a, b, u), n - b)
            for b in stars
            for u in extension.union_sizes(n, a, b)
        ]
        rows.add(space + [(rank.F(a), -n)], "rank-star-space", a)
        leaves = [
            (rank.W(a, b, u), u - b - 1)
            for b in stars
            for u in extension.union_sizes(n, a, b)
            if u > b + 1
        ]
        rows.add(leaves + [(rank.F(a), 3 - a)], "three-centers", a)
    for b in stars:
        hits = [
            (rank.W(a, b, u), u - b - 1)
            for a in residual
            for u in extension.union_sizes(n, a, b)
            if u > b
        ]
        rows.add([(v, 1) for v, _ in hits] + [(rank.S(b), -k)], "center-budget", b)
        rows.add(hits + [(rank.S(b), -(k - 4) * (n - b - 1))], "leaf-budget", b)
    return rows


def export(path, n, m):
    if n not in range(17, 22) or m not in range(141, 151, 2):
        raise ValueError("Expected a normalized triple-free sub-151 frontier case")
    rows = order_rows(n, m)
    extras = chain(
        local_rows(),
        hull_rows(rank),
        leaf_rows(rank, extension.caps(n, 0), n, m, range(4, 8)),
    )
    return write_conic_model(
        path,
        n,
        m,
        chain(rows.values(), extras),
        mark_moments=lambda ell: gram_layers(n, ell),
        scalar_psd=True,
    )
