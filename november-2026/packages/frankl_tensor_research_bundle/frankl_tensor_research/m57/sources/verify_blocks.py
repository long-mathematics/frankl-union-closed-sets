#!/usr/bin/env python3
"""Standard-library mathematical replay, independent of the SAT clauses."""
from __future__ import annotations
import argparse
import json
from pathlib import Path


def verify(result):
    p = result["parameters"]
    w, n, m = p["ordinary_coordinates"], p["n"], p["m"]
    cap, min_size = p["frequency_cap"], p["minimum_nonempty_size"]
    blocks = result["blocks"]
    bits = {"L": 0, "R": 2, "S": 1, "T": 3}
    W = (1 << w) - 1
    full = (1 << n) - 1
    assert n == w + 2
    assert sum(len(v) for v in blocks.values()) == m
    assert {name: len(rows) for name, rows in blocks.items()} == p["block_sizes"]
    for name, rows in blocks.items():
        assert len(rows) == len(set(rows))
        assert all(0 <= mask <= W for mask in rows)
        if name != "L":
            assert rows == sorted(rows)
    assert blocks["L"][0] == 0
    assert blocks["T"][-1] == W

    rel = {(i, j) for i, j in result["strict_poset_relations"]}
    assert all(0 <= i < j < w for i, j in rel)
    assert all((i, k) in rel for i, j in rel for j2, k in rel if j == j2)
    for j in range(w):
        expected = (1 << j) | sum(1 << i for i in range(j) if (i, j) in rel)
        assert blocks["L"][j + 1] == expected
    assert len(blocks["L"]) == w + 2
    Q = blocks["L"][-1]
    assert Q != 0 and Q not in blocks["L"][1:-1]
    for rows in blocks.values():
        for row in rows:
            assert all(not row & (1 << j) or row & (1 << i) for i, j in rel)

    complement = {row | (bits[name] << w)
                  for name, rows in blocks.items() for row in rows}
    assert len(complement) == m
    assert 0 in complement and full in complement
    assert all(A & B in complement for A in complement for B in complement)
    family = {full ^ A for A in complement}
    assert len(family) == m and 0 in family and full in family
    assert all(A | B in family for A in family for B in family)
    degrees = [sum(bool(A & (1 << i)) for A in family) for i in range(n)]
    assert all(degree <= cap for degree in degrees)
    assert degrees[w] == degrees[w + 1] == len(blocks["L"]) + p["side_size"]
    assert min(A.bit_count() for A in family if A) >= min_size
    assert sum(degree == cap for degree in degrees[:w]) >= p["additional_critical_W_coordinates"]
    if p["optional_first_shell_frequency_band"]:
        counts = [m - degree for degree in degrees[:w]]
        assert all(count == 28 or count >= 29 for count in counts)
        assert sum(count in (29, 30) for count in counts) <= 1
    # Separation and the exact W-column implication poset are checked directly.
    columns = [{A for A in family if A & (1 << i)} for i in range(n)]
    assert len({frozenset(col) for col in columns}) == n
    assert all(((columns[i] <= columns[j]) == (i == j or (i, j) in rel))
               for i in range(w) for j in range(w))
    if p.get("fixed_blocks"):
        for name, masks in p["fixed_blocks"].items():
            assert blocks[name] == masks
    return {
        "checked_intersections": m * m,
        "checked_unions": m * m,
        "original_family": sorted(family),
        "original_frequencies": degrees,
        "all_original_coordinates_strictly_rare": all(2 * degree < m for degree in degrees),
        "minimum_nonempty_member_size": min(A.bit_count() for A in family if A),
        "exact_W_implication_poset_checked": True,
        "critical_pair_codegree": sum(bool(A & (1 << w)) and bool(A & (1 << (w + 1)))
                                      for A in family),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("result")
    args = parser.parse_args()
    data = json.loads(Path(args.result).read_text())
    assert data["status"] == "sat"
    print(json.dumps(verify(data), indent=2))
