"""Verify the two-dimer exclusion at 149 members by counting local four-set unions."""

import argparse
from collections import Counter, defaultdict
import gzip
from itertools import combinations
import json
from math import gcd
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from four_sets import MEMBERS, PARTS, POINTS, RESIDUAL, extension, linear_rows, marked_masks, rank
from conic_build import marked_basis

BINS = [(0, 20), *((i, i) for i in range(21, 26)), (26, 131)]
PAIR_CAPS = {
    5: [0, 0, 1, 3, 6],
    6: [0, 0, 1, 3, 4, 6, 9],
    7: [0, 0, 1, 2, 3, 4, 6, 7, 8, 10],
    8: [k // 2 for k in range(12)],
}


def profiles(use_rust=False):
    with tempfile.TemporaryDirectory() as dest:
        exe = Path(dest) / "profiles"
        if use_rust:
            compiler = [os.environ.get("RUSTC", "rustc"), "-O", HERE / "enumerate.rs"]
        else:
            compiler = [os.environ.get("CXX", "g++"), "-std=c++17", "-O3", HERE / "profiles.cpp"]
        subprocess.run([*compiler, "-o", exe], check=True)
        run = subprocess.run([exe], check=True, text=True, capture_output=True)
        if use_rust:
            caps = [
                list(map(int, line.split())) for line in run.stderr.splitlines() if line.strip()
            ]
            if caps != [[u, *PAIR_CAPS[u]] for u in (5, 6, 7)]:
                raise ValueError("Independent enumeration returned different pair caps")
        result = run.stdout
    table = defaultdict(list)
    for line in result.splitlines():
        u, k, pairs, fives, sixes = map(int, line.split())
        if not 5 <= u <= 7 or not 0 <= pairs <= PAIR_CAPS[u][k]:
            raise ValueError("A local enumeration exceeds the pair cap")
        table[u].append((k, pairs, fives, sixes))
    if {u: len(rows) for u, rows in table.items()} != {5: 5, 6: 36, 7: 844}:
        raise ValueError("Unexpected enumeration size")
    return table


def collision_rows():
    for u, values in PAIR_CAPS.items():
        # Supporting lines den * 2p <= slope * k + rhs for one family member.
        lines = {(1, 0, 2 * max(values))}
        for a, b in combinations(range(len(values)), 2):
            slope, den = 2 * (values[b] - values[a]), b - a
            rhs = 2 * values[a] * den - slope * a
            if slope >= 0 and all(2 * v * den <= slope * k + rhs for k, v in enumerate(values)):
                divisor = gcd(den, gcd(slope, rhs))
                lines.add((den // divisor, slope // divisor, rhs // divisor))
        for den, slope, rhs in sorted(lines):
            yield (
                [
                    (rank.k(4, 4, u), den),
                    (rank.k(4, u, u), -slope),
                    (rank.W(4, u, u), -slope),
                    (rank.F(u), -rhs),
                    (rank.S(u), -rhs),
                ],
                0,
            )


def equal(terms):
    yield terms, 0
    yield [(key, -w) for key, w in terms], 0


def model_rows(lo, hi, table):
    yield from linear_rows(lo, hi)
    yield from collision_rows()
    for u in (6, 7):
        # Each local variable is the number of rank-u outputs of its profile.
        var = {p: ("four-local", u, *p) for p in table[u]}
        yield from equal([(v, 1) for v in var.values()] + [(rank.F(u), -1), (rank.S(u), -1)])
        yield from equal(
            [(v, p[0]) for p, v in var.items()] + [(rank.k(4, u, u), -1), (rank.W(4, u, u), -1)]
        )
        yield from equal([(v, 2 * p[1]) for p, v in var.items()] + [(rank.k(4, 4, u), -1)])
        for a in range(5, u):
            yield (
                [(v, p[a - 3]) for p, v in var.items()]
                + [(rank.k(a, u, u), -1), (rank.W(a, u, u), -1)],
                0,
            )


def mixed_gram(tag):
    _, ell, residual_weights, mark_weights = tag
    if type(ell) is not int or not 0 <= ell <= POINTS // 2:
        raise ValueError("Invalid Gram degree")
    rr = [a for a in range(4, POINTS - 1) if ell <= a <= POINTS - ell]
    mm, known = marked_basis(POINTS, ell, marked_masks(PARTS))
    if (
        len(residual_weights) != len(rr)
        or len(mark_weights) != len(mm)
        or any(type(v) is not int for v in residual_weights + mark_weights)
    ):
        raise ValueError("Invalid integer Gram weights")
    r, m = list(zip(rr, residual_weights)), list(zip(mm, mark_weights))
    rhs = sum(x * y * known[b, c] for b, x in m for c, y in m)
    terms = [
        (rank.k(a, b, u), -x * y * rank.gram(POINTS, a, b, u, ell))
        for a, x in r
        for b, y in r
        if x and y
        for u in extension.union_sizes(POINTS, a, b)
    ]
    terms += [
        (rank.W(a, b, u), -2 * x * y * rank.gram(POINTS, a, b, u, ell))
        for a, x in r
        for b, y in m
        if x and y
        for u in extension.union_sizes(POINTS, a, b)
    ]
    return terms, rhs


def verify(lo, hi, prices, table):
    rows = list(model_rows(lo, hi, table))
    total = Counter()
    rhs = 0
    for tag, price in prices:
        if type(price) is not int or price <= 0:
            raise ValueError("Expected a positive integer price")
        if type(tag) is int and 0 <= tag < len(rows):
            terms, b = rows[tag]
        elif isinstance(tag, list) and tag[0] == "mixed":
            terms, b = mixed_gram(tag)
        elif isinstance(tag, list) and tag[0] == "en":
            terms, b = extension.inequality(POINTS, {}, tag, RESIDUAL)
        else:
            raise ValueError("Unknown row")
        rhs += price * b
        for key, coefficient in terms:
            total[key] += price * coefficient
    # Marked ranks are 14,15,16: every rank-6 or rank-7 member is residual.
    # Each of those members is assigned one local profile.
    mass = {
        "y": RESIDUAL**2,
        "w": (POINTS + 1) * RESIDUAL,
        "S": POINTS + 1,
        "cube": RESIDUAL,
        "orbit": RESIDUAL,
        "four-local": RESIDUAL,
    }
    minima = dict.fromkeys(mass, 0)
    for key, c in total.items():
        block = "y" if isinstance(key[0], int) else key[0]
        minima[block] = min(minima[block], c)
    if sum(mass[k] * v for k, v in minima.items()) <= rhs:
        raise ValueError(f"No strict contradiction for [{lo}, {hi}]")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--export",
        metavar="FILE.cbf",
        type=Path,
        help="export a numerical instance with MOSEK Fusion",
    )
    parser.add_argument("--bin", type=int, nargs=2, metavar=("LOW", "HIGH"))
    parser.add_argument(
        "--rust", action="store_true", help="use the independent Rust local enumeration"
    )
    args = parser.parse_args()
    table = profiles(args.rust)
    if args.export:
        if args.bin is None:
            parser.error("--export requires --bin LOW HIGH")
        from four_sets import write_conic_model

        lo, hi = args.bin
        print(
            write_conic_model(
                args.export,
                POINTS,
                MEMBERS,
                model_rows(lo, hi, table),
                mark_masks=marked_masks(PARTS),
                scalar_psd=True,
            )
        )
        return
    if args.bin:
        parser.error("--bin is used with --export")
    archive = json.loads(gzip.decompress((HERE / "certificates.json.gz").read_bytes()))
    if set(archive) != {f"{lo}-{hi}" for lo, hi in BINS}:
        raise ValueError("Incomplete four-set coverage")
    for lo, hi in BINS:
        prices = archive[f"{lo}-{hi}"]
        verify(lo, hi, prices, table)
        print(f"{lo}..{hi} four-sets: {len(prices)} positive prices, exact contradiction")


if __name__ == "__main__":
    main()
