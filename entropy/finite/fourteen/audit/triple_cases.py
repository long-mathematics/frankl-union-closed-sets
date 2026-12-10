"""Check graph types, nonfull base coverage and certificate tags for triples."""

import argparse
import gzip
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import factorial, prod
from pathlib import Path


def require_equal(actual, expected, description):
    if actual != expected:
        raise ValueError(f"{description}: {actual!r} != {expected!r}")


def partitions(n, minimum=1):
    if n == 0:
        yield ()
        return
    for length in range(minimum, n + 1):
        for rest in partitions(n - length, length):
            yield (length, *rest)


def graph_counts(n, max_edges):
    """Burnside count of ordinary simple graphs, classified by edge count."""
    orbits = [Fraction(0)] * (max_edges + 1)
    for cycle_type in partitions(n):
        permutation = []
        for length in cycle_type:
            start = len(permutation)
            permutation.extend(range(start + 1, start + length))
            permutation.append(start)

        edges = set(combinations(range(n), 2))
        fixed = [1] + [0] * max_edges
        while edges:
            current = next(iter(edges))
            length = 0
            while current in edges:
                edges.remove(current)
                current = tuple(sorted(permutation[v] for v in current))
                length += 1
            # A fixed graph contains all edges of this orbit, or none.
            for size in range(max_edges, length - 1, -1):
                fixed[size] += fixed[size - length]

        centralizer = prod(
            length ** count * factorial(count)
            for length, count in Counter(cycle_type).items()
        )
        for size, count in enumerate(fixed):
            orbits[size] += Fraction(count, centralizer)
    return orbits


def read_certificate(path):
    with gzip.open(path, "rt", encoding="utf-8") as payload:
        return json.load(payload)


def nonfull_bases(proof_dir):
    """Enumerate labelled assignments then reduce by column and row symmetry."""
    keys = set(read_certificate(proof_dir / "triples-nonfull.json.gz"))
    found = set()
    for r, expected_profiles, expected_assignments in [(1, 3, 231), (2, 19, 8648)]:
        n = 14 - 3 * r
        full = (1 << n) - 1
        allowed = [base for base in range(1 << n) if (full ^ base).bit_count() <= 3]
        multiplicity = Counter()
        for assignment in product(allowed, repeat=r):
            if all(base == full for base in assignment):
                continue
            # Sorting the columns quotients by the permutation of free points.
            # With two triples their names may also be exchanged.
            orders = (assignment,) if r == 1 else (assignment, assignment[::-1])
            forms = []
            for order in orders:
                columns = [sum(((base >> i) & 1) << j for j, base in enumerate(order))
                           for i in range(n)]
                forms.append("".join(map(str, sorted(columns))))
            multiplicity[f"{r}-{min(forms)}"] += 1
        found.update(multiplicity)
        require_equal(len(multiplicity), expected_profiles, "number of profiles")
        require_equal(sum(multiplicity.values()), expected_assignments, "labelled bases")
        print(f"{r} triple(s): {len(multiplicity)} nonfull profiles, "
              f"{sum(multiplicity.values())} labelled nonfull assignments")
    require_equal(found, keys, "nonfull proof keys")


# The final-stage files below are exactly the seven invoked by audit_all_trees.py.
# In particular, the archival stars-6 file belongs to a different case division.
EMPTY = frozenset()
FINAL_TAGS = {("smallcap", 4, 4, 98), ("smallfloor", 4, 11),
              ("triple-range", 1, 2, -1), ("triple-range", 1, 2, 1)}
FINAL = ("nonstar-5", "stars-5", "exact-3", "exact-4", "disjoint-two-2",
         "vertex-two-2", "linear-1")
SIZE_TAGS = {"total", "totalfloor", "small", "smallcap", "smallfloor", "triple-range"}


def inventory(proof_dir):
    def groups():
        for pattern, num_files, leaves, direct, rows in (
            ("triples-path-*", 2, 4, 0, 2617), ("matching-*", 14, 14, 0, 6943),
            ("mixed-triples-*", 2, 91, 0, 112173), ("four-pure-*", 22, 36, 0, 19535),
            ("disjoint-3-*", 91, 93, 0, 52087), ("intersecting-*", 123, 95, 44, 26894),
        ):
            files = sorted(proof_dir.glob(pattern + ".json.gz"))
            require_equal(len(files), num_files, pattern)
            yield pattern, files, (leaves, direct, rows), EMPTY
        for name, counts, tags in (
            ("triples-nonfull", (89, 0, 124057), EMPTY),
            ("triples-four-cap-10", (35, 0, 8103), {("smallcap", 4, 4, 10)}),
        ):
            yield name, [proof_dir / (name + ".json.gz")], counts, tags
        files = [proof_dir / f"with-triples-{stage}.json.gz" for stage in FINAL]
        yield "final", files, (406, 0, 249383), FINAL_TAGS

    for name, files, counts, expected_tags in groups():
        size_tags, row_types = set(), set()
        totals = Counter()

        def visit(tree):
            kind = tree[0]
            if kind == "split":
                _, _, present, absent = tree
                visit(present)
                visit(absent)
            elif kind == "linear":
                totals["linear"] += 1
                for weight, tag, *args in tree[1]:
                    if type(weight) is not int or weight <= 0:
                        raise ValueError((tag, weight))
                    row_types.add(tag)
                    if tag in SIZE_TAGS:
                        size_tags.add((tag, *args))
                    totals["rows"] += 1
            elif tree == ["count"]:
                totals["direct"] += 1
            else:
                raise ValueError(f"Unrecognized tree node: {kind}")

        for path in files:
            data = read_certificate(path)
            if name == "final":
                for _, _, tree, _, reducible in data["cases"]:
                    require_equal(reducible, False, "reducibility flag")
                    visit(tree)
            elif isinstance(data, dict):
                for tree in data.values():
                    visit(tree)
            else:
                visit(data)

        actual = tuple(totals[k] for k in ("linear", "direct", "rows"))
        require_equal(actual, counts, name)
        require_equal(size_tags, expected_tags, name)
        if name == "triples-nonfull" and "triple-complement" in row_types:
            raise ValueError("Full-complement row used to prove itself")
        if any("reducib" in tag for tag in row_types):
            raise ValueError(f"Unexpected reducibility assumption in {name}")
        print(f"{name}: {actual[0]} linear leaves, {actual[1]} conflicts, "
              f"{actual[2]} weighted rows, count tags {sorted(size_tags)}")

    moment = read_certificate(proof_dir / "all-four-moment-bound.json.gz")
    tags = {tuple(row) for (_, _, row), _ in moment["rows"] if row[0] in SIZE_TAGS}
    require_equal(len(moment["rows"]), 1118, "moment rows")
    require_equal(tags, {("small", "hi", 2), ("total", "hi", 16384)}, "moment limits")
    print(f"Four-set moment bound: 1118 rows, count tags {sorted(tags)}")


def check_example():
    """A rare marked triple may have a full fibre over a proper exterior base."""
    marked = 0b111
    base = sum(1 << i for i in range(3, 9))
    extra = 1 << 9
    family = {0, marked, base | marked | extra}
    family.update(base | trace for trace in range(8))
    for i in range(6):
        tag = base ^ (1 << (3 + i))
        centre = 1 << (i % 3)
        family.update(tag | trace for trace in range(8)
                      if trace & centre == 0 or trace == marked)
    actual_base = 0
    for member in family:
        if member & marked == 0:
            actual_base |= member
    require_equal(len(family), 41, "example size")
    require_equal([sum(bool(row & bit) for row in family) for bit in (1, 2, 4)],
                  [20] * 3, "example marked frequencies")
    require_equal(all((x | y) in family for x in family for y in family), True, "unions")
    require_equal(actual_base, base, "maximal base")
    require_equal(all((base | trace) in family for trace in range(8)), True, "full fibre")
    require_equal((base | extra) in family, False, "full exterior membership")
    print("41-member example: each marked degree is 20 and the full exterior is absent.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("proof_dir", type=Path, help="extracted 14点 directory")
    args = parser.parse_args()
    counts = graph_counts(12, 5)
    require_equal(counts, [1, 1, 2, 5, 11, 26], "Burnside graph counts")
    print("Unlabelled graphs on 12 points with 0 through 5 edges:", *counts)
    nonfull_bases(args.proof_dir)
    inventory(args.proof_dir)
    check_example()


if __name__ == "__main__":
    main()
