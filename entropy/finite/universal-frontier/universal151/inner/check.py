"""Verify the case cover for the triple-free antichains on 18 and 19 points."""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
from itertools import combinations
import json
from math import comb
from pathlib import Path
from tempfile import TemporaryDirectory

from model import build_case, pair, refine, representative
from broad import receipts, strict

HERE = Path(__file__).resolve().parent

if not __debug__:
    raise RuntimeError("Run the verifier without -O")


def masks(n):
    return [sum(1 << i for i in points) for points in combinations(range(n), 4)]


def pattern(row, blocks):
    return tuple((row & b).bit_count() for b in blocks)


def catalogue(n, overlap, third=None):
    """Enumerate concrete subsets independently of the optimizer."""
    a, b, blocks = pair(n, overlap)
    fixed = [a, b]
    if third:
        c = representative(blocks, third)
        blocks = refine(blocks, c)
        fixed.append(c)
    possibilities = set()
    for row in masks(n):
        if any((row & h).bit_count() > overlap for h in fixed):
            continue
        if third and (row & (a | b)).bit_count() > (c & (a | b)).bit_count():
            continue
        s = pattern(row, blocks)
        if third is None and s[1] > s[2]:
            s = (s[0], s[2], s[1], s[3])
        possibilities.add(s)
    return possibilities


def verify(rebuild=False):
    records = json.loads(gzip.decompress((HERE / "runs.json.gz").read_bytes()))
    lookup = {}
    decisions = Counter()
    dual_engine = 0
    for row in records:
        key = (row["n"], row["overlap"], tuple(row["third"]), tuple(row["fourth"]))
        if key in lookup:
            raise ValueError(f"Repeated input {key}")
        closed, digest = receipts(row["solvers"])
        if not closed or any(s.get("threads") != 1 or not 0 < s["seconds_limit"] <= 300 for s in row["solvers"]):
            raise ValueError(f"No acceptable single-thread decision for {key}")
        lookup[key] = row, digest
        decisive = [s["solver"] for s in row["solvers"] if strict(s)]
        decisions[decisive[0]] += 1
        dual_engine += len(set(decisive)) == 2

    # A linear family of ten four-sets has more distinct unions of <=3 sets
    # than these 149 rows could contain, even allowing the empty union.
    assert sum(comb(10, j) for j in range(4)) > 149
    visited = set()
    with TemporaryDirectory() as directory:
        path = Path(directory) / "input.cbf"

        def leaf(n, overlap, third=(), fourth=()):
            key = (n, overlap, third, fourth)
            row, digest = lookup[key]
            visited.add(key)
            if rebuild:
                md = build_case(path, row)
                if md != row["build"] or sha256(path.read_bytes()).hexdigest() != digest:
                    raise ValueError(f"Model failed to regenerate for {key}")

        for n in (18, 19):
            leaf(n, -1)
            for overlap in (2, 3):
                for third in catalogue(n, overlap):
                    if (n, overlap, third, ()) in lookup:
                        leaf(n, overlap, third)
                    else:
                        for fourth in catalogue(n, overlap, third):
                            leaf(n, overlap, third, fourth)
    if len(visited) != 89 or visited != lookup.keys():
        raise ValueError("Coverage includes an unexpected receipt")
    if dual_engine != len(visited):
        raise ValueError("Expected two independent decisions on every inner input")
    print(f"{len(visited)} conic inputs cover both 149-member antichains on 18 and 19 points.")
    print("First decisive statuses:", dict(sorted(decisions.items())))
    print(f"Inputs with explicit decisions from both engines: {dual_engine}.")
    if rebuild:
        print("All input dimensions and SHA-256 digests regenerated.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true")
    verify(parser.parse_args().rebuild)
