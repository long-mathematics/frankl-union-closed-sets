"""Verify all cube sizes, arithmetic rays, cube incidences and strict numerical verdicts."""

from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
import json

from cube import HERE, C, export, extension, rank, rows


def check_cube(n, r):
    # Check the coefficients in the projection on all 8 explicit T-traces.
    masks = range(8)
    for s in masks:
        h = s.bit_count()
        for p in range(4):
            actual = Counter((s | t).bit_count() for t in masks if t.bit_count() == p)
            predicted = Counter(
                {h + p - k: C(h, k) * C(3 - h, p - k) for k in range(min(h, p) + 1)}
            )
            assert actual == predicted
    # The intersection subtracted when both inputs are from their cube layer.
    for p, q in product(range(4), repeat=2):
        actual = Counter(
            (s | t).bit_count()
            for s, t in product(masks, repeat=2)
            if s.bit_count() == p and t.bit_count() == q
        )
        for u in range(4):
            k = p + q - u
            assert actual[u] == C(3, p) * C(p, k) * C(3 - p, q - k)
    # A cube member of ranks r and r+1 has <2 triple points. Its pair-trace
    # members can coincide with a marked omission only when the exterior is full.
    for s in masks:
        p = s.bit_count()
        permitted_mark = p == 3 or (p == 2 and r == n - 3)
        if p < 2 or (p == 2 and r < n - 3):
            assert not permitted_mark


def cube_gram(n, r, tag):
    """Negative squared norm of a linear combination of residual and cube layers."""
    _, ell, *weights = tag
    assert type(ell) is int and 0 <= ell <= n // 2
    residual = list(range(max(3, ell), min(n - 2, n - ell) + 1))
    cube_ranks = list(range(max(r, ell), min(n - ell, r + 3) + 1))
    assert len(weights) == len(residual) + len(cube_ranks)
    assert all(type(x) is int for x in weights)
    v = dict(zip(residual, weights))
    t = dict(zip(cube_ranks, weights[len(residual) :]))
    terms = []
    for a, x in v.items():
        for b, y in v.items():
            for u in extension.union_sizes(n, a, b):
                terms.append((rank.k(a, b, u), -x * y * rank.gram(n, a, b, u, ell)))
        for b, y in t.items():
            for u in extension.union_sizes(n, a, b):
                terms.append((rank.W(a, b, u), -2 * x * y * rank.gram(n, a, b, u, ell)))
    members = [((1 << r) - 1) | (s << r) for s in range(8)]
    bound = 0
    for A, B in product(members, repeat=2):
        a, b = A.bit_count(), B.bit_count()
        if a in t and b in t:
            bound += t[a] * t[b] * rank.gram(n, a, b, (A | B).bit_count(), ell)
    return terms, bound


def exact(case):
    m = case["members"]
    source = list(rows(case["points"], m, case["base"]))
    combined = Counter()
    rhs = 0
    prices = case["integer_multipliers"]
    assert prices
    seen = set()
    for label, price in prices:
        assert type(price) is int and price > 0
        if isinstance(label, list):
            tag = tuple(label)
            n = case["points"]
            if tag[0] == "cube-gram":
                terms, bound = cube_gram(n, case["base"], tag)
            else:
                assert tag[0] in ("en", "gram")
                terms, bound = extension.inequality(n, {}, tag, m - n - 2)
        else:
            tag = label
            assert type(tag) is int and 0 <= tag < len(source)
            terms, bound = source[tag]
        assert tag not in seen
        seen.add(tag)
        for variable, c in terms:
            combined[variable] += c * price
        rhs += bound * price
    # All the variables count rows, fibers, or ordered pairs of actual rows.
    assert m * m * sum(min(c, 0) for c in combined.values()) > rhs


def verdict(s):
    return (
        s["solver"] == "copt"
        and s["status"] == "infeasible"
        or s["solver"] == "mosek"
        and s["status"] == "solsta.prim_infeas_cer"
        and s["problem_status"] == "prosta.prim_infeas"
    )


def main(rebuild):
    with gzip.open(HERE / "runs.json.gz", "rt") as stream:
        cases = json.load(stream)
    target = {(16, m, r) for m in (143, 145, 147, 149) for r in range(8, 14)}
    target.update((17, 141, r) for r in range(8, 15))
    assert len(cases) == len(target) == 31
    checked = set()
    exact_count = 0
    with TemporaryDirectory() as temporary:
        cbf = Path(temporary) / "input.cbf"
        for case in cases:
            key = (case["points"], case["members"], case["base"])
            assert key in target and key not in checked
            checked.add(key)
            check_cube(key[0], key[2])
            assert case["solves"] and all(
                s["sha256"] == case["sha256"] and s["threads"] == 1
                for s in case["solves"]
            )
            assert any(verdict(s) for s in case["solves"])
            assert not any(
                s["status"]
                in (
                    "optimal",
                    "solsta.optimal",
                    "feasible",
                    "solsta.prim_and_dual_feas",
                    "solsta.prim_feas",
                )
                for s in case["solves"]
            )
            if "integer_multipliers" in case:
                exact(case)
                exact_count += 1
            if rebuild:
                assert export(cbf, *key) == case["build"]
                assert sha256(cbf.read_bytes()).hexdigest() == case["sha256"], key
    assert checked == target and exact_count == 31
    print(
        f"{len(checked)} disjoint-cube sizes verified, including {exact_count} exact integer LP exclusions."
    )
    if rebuild:
        print("All 31 conic inputs regenerate with matching SHA-256.")


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--rebuild", action="store_true")
    main(p.parse_args().rebuild)
