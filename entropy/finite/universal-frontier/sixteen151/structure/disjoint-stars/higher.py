"""Exact verification of the star and cube inequalities on a 145–149 member branch."""

from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
import gzip
import json
from pathlib import Path

from constraints import CUBE, rows
from joint import tangent

spec = spec_from_file_location("disjoint_cube_checks", CUBE / "check.py")
old = module_from_spec(spec)
spec.loader.exec_module(old)


def verify(n, m, r, multipliers):
    if not multipliers:
        raise ValueError("Empty certificate")
    source = list(rows(n, m, r))
    seen = set()
    coefficients = Counter()
    total = 0
    for tag, price in multipliers:
        assert type(price) is int and price > 0
        if isinstance(tag, list):
            tag = tuple(tag)
            if tag[0] == "star-gram":
                terms, rhs = tangent(n, r, tag)
            elif tag[0] == "cube-gram":
                terms, rhs = old.cube_gram(n, r, tag)
            else:
                assert tag[0] in ("en", "gram")
                terms, rhs = old.extension.inequality(n, {}, tag, m - n - 2)
        else:
            assert type(tag) is int and 0 <= tag < len(source)
            terms, rhs = source[tag]
        assert tag not in seen
        seen.add(tag)
        for variable, weight in terms:
            coefficients[variable] += weight * price
        total += rhs * price
    # Counts of rows, fibers, and ordered pairs are bounded by m^2.
    # The added star-partition selectors have actual values zero or one.
    assert m * m * sum(min(0, v) for v in coefficients.values()) > total


def audit_marked_rows(n, r):
    """Check projected marks and forced cube-to-mark pairs from explicit bit masks."""
    from constraints import partitions, star_rows

    c = n - 3 - r
    choices = ([q for q in partitions(r, r - 7) if len(q) >= 5], list(partitions(c, c)))
    B = (1 << r) - 1
    T = 7 << (n - 3)
    C = ((1 << n) - 1) ^ (T | B)
    for i in {0, len(choices[0]) // 2, len(choices[0]) - 1}:
        for j in {0, len(choices[1]) - 1}:
            inside, outside = choices[0][i], choices[1][j]
            values = Counter(
                {("star-part", "inside", i): 1, ("star-part", "outside", j): 1}
            )
            marked = [(1 << n) - 1]
            offset = 0
            for size in (*inside, *outside, 1, 1, 1):
                omitted = ((1 << size) - 1) << offset
                marked.append(marked[0] ^ omitted)
                marked.extend(
                    marked[0] ^ (1 << leaf) for leaf in range(offset + 1, offset + size)
                )
                offset += size
            assert len(marked) == len(set(marked)) == n + 1
            if C:
                assert [s for s in marked if not s & C] == (
                    [B | T] if len(outside) == 1 else []
                )
            for s in marked:
                b = s.bit_count()
                values[old.rank.S(b)] += 1
                values[
                    "cube-row",
                    "M",
                    (s & B).bit_count(),
                    (s & C).bit_count(),
                    (s & T).bit_count(),
                ] += 1
                for p in range(8):
                    if p.bit_count() > 2 or (not c and p.bit_count() == 2):
                        continue
                    A = B | (p << (n - 3))
                    assert A not in marked
                    a, u = A.bit_count(), (A | s).bit_count()
                    key = (
                        ("ordinary", a, b, u)
                        if r <= b <= r + 3
                        else old.rank.W(a, b, u)
                    )
                    values[key] += 1
            for terms, rhs in star_rows(n, 149, r):
                # The aggregate pure-degree inequality uses the actual H. Its
                # constants can be checked independently from the marked incidences.
                if any(k[:2] == ("cube-row", "R") for k, v in terms):
                    exterior_marked = sum((s & B).bit_count() for s in marked if s & C)
                    selector_terms = sum(
                        values[k] * v for k, v in terms if k[0] == "star-part"
                    )
                    assert exterior_marked == n * r + selector_terms
                else:
                    assert sum(values[k] * v for k, v in terms) <= rhs


def audit_joint(n):
    """Check representative layer quadratic forms against ordered pairs of explicit sets."""
    from itertools import product
    from constraints import partitions
    from joint import gram_entries

    r = n - 3
    shapes = [p for p in partitions(r, r - 7) if len(p) >= 5]
    ground = frozenset(range(n))
    B = frozenset(range(r))
    cube = [B | frozenset(r + j for j in range(3) if s & (1 << j)) for s in range(8)]
    for position in sorted({0, len(shapes) // 2, len(shapes) - 1}):
        shape = shapes[position]
        marked = [ground]
        i = 0
        for b in (*shape, 1, 1, 1):
            marked.append(ground - frozenset(range(i, i + b)))
            marked.extend(ground - {leaf} for leaf in range(i + 1, i + b))
            i += b
        residual = [frozenset(range(j, j + 4)) for j in range(4)]
        residual.extend(frozenset(range(j)) for j in range(6, n - 1))
        for ell in (0, 2, 5):
            sizes, _ = gram_entries(n, r, ell)
            allowed = lambda a: ell <= a <= n - ell
            R = [a for a in range(3, n - 1) if allowed(a)]
            C = [b for b in range(r, r + 4) if allowed(b)]
            # Recover the exact deterministic union of all possible admissible marked ranks.
            M = sorted(
                {
                    b
                    for p in shapes
                    for b in (n, n - 1, *(n - k for k in p))
                    if allowed(b)
                }
            )
            assert sizes == R + C + M
            weights = [(i * 7 + 3) % 13 - 6 for i in range(len(sizes))]
            v = dict(zip(R, weights))
            t = dict(zip(C, weights[len(R) :]))
            w = dict(zip(M, weights[len(R) + len(C) :]))
            rows = [
                (s, h[len(s)])
                for items, h in ((residual, v), (cube, t), (marked, w))
                for s in items
                if len(s) in h
            ]
            norm = sum(
                x * y * old.rank.gram(n, len(A), len(B), len(A | B), ell)
                for A, x in rows
                for B, y in rows
            )
            assert norm >= 0
            values = Counter()
            for A, D in product(residual, repeat=2):
                if len(A) <= len(D):
                    values[old.rank.k(len(A), len(D), len(A | D))] += 1
            for A in residual:
                for D in cube:
                    values[old.rank.W(len(A), len(D), len(A | D))] += 1
                for D in marked:
                    a, b, u = len(A), len(D), len(A | D)
                    key = (
                        ("ordinary", a, b, u)
                        if r <= b <= r + 3
                        else old.rank.W(a, b, u)
                    )
                    values[key] += 1
            values["star-part", "inside", position] = 1
            terms, rhs = tangent(n, r, ("star-gram", ell, *weights))
            assert rhs - sum(c * values[k] for k, c in terms) == norm


def main(members):
    home = Path(__file__).resolve().parent
    for m in members:
        with gzip.open(home / f"certificates{m}.json.gz", "rt") as stream:
            cases = json.load(stream)
        grounds = (17, 18, 19, 20, 21) if m == 149 else (17, 18, 19, 20)
        expected = {(n, r) for n in grounds for r in range(8, n - 2)}
        assert len(cases) == len(expected)
        for case in cases:
            n, r = case["points"], case["base"]
            assert case["members"] == m and (n, r) in expected
            expected.remove((n, r))
            verify(n, m, r, case["integer_multipliers"])
        assert not expected
        print(
            f"{m} members and one triple: {len(cases)} exact disjoint-base certificates verified."
        )


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--members",
        type=int,
        choices=(145, 147, 149),
        nargs="+",
        default=(145, 147, 149),
    )
    parser.add_argument(
        "--audit-joint",
        action="store_true",
        help="compare joint Gram entries with explicit ordered pairs of sets",
    )
    args = parser.parse_args()
    main(args.members)
    if args.audit_joint:
        for n in (17, 18, 19, 20, 21):
            for r in range(8, n - 2):
                audit_marked_rows(n, r)
            if n <= 20:
                audit_joint(n)
        print(
            "Joint Gram quadratic forms match explicit ordered-pair sums on all four grounds."
        )
