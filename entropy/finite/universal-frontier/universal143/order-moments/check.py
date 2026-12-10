"""Check marked moments against physical star orders and replay the compact-model inventory."""

import argparse
from collections import Counter
import gzip
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from model import export, gram_layers, moment, rank
from mark_products import check_histograms
from star_orders import marked_masks, partitions
from conic_build import marked_basis

HERE = Path(__file__).resolve().parent


def check_gram(n, shape):
    marks = marked_masks(shape)
    counts = Counter(s.bit_count() for s in marks)
    values = {rank.S(b): counts[b] for b in range(8, n + 1)}
    values.update(
        {
            moment(n, b, c): counts[b] * counts[c]
            for b in range(8, n)
            for c in range(b, n)
        }
    )
    for ell in range(n // 2 + 1):
        _, direct = marked_basis(n, ell, marks)
        layers, products = gram_layers(n, ell)
        for b in layers:
            for c in layers:
                value = sum(values[k] * table.get((b, c), 0) for k, table in products)
                if value != direct.get((b, c), 0):
                    raise ValueError(
                        f"Incorrect marked Gram entry at {(shape, ell, b, c)}"
                    )


def check(rebuild=False):
    records = json.loads(gzip.decompress((HERE / "runs.json.gz").read_bytes()))
    expected = {(18, 141), (19, 141), (20, 141), (17, 143)}
    if {(r["points"], r["members"]) for r in records} != expected or len(
        records
    ) != len(expected):
        raise ValueError("Wrong compact verification inventory")
    with TemporaryDirectory() as dest:
        cbf = Path(dest) / "order-free.cbf"
        for row in records:
            n, m = row["points"], row["members"]
            shapes = [p for p in partitions(n, n - 3) if p[0] <= n - 8]
            check_histograms(n, shapes, marked_masks)
            for p in (shapes[0], shapes[len(shapes) // 2], shapes[-1]):
                check_gram(n, p)
            solvers = row["solvers"]
            digests = {s["sha256"] for s in solvers}
            if (
                len(digests) != 1
                or len(bytes.fromhex(next(iter(digests)))) != 32
                or not any(
                    (s["solver"], s["status"]) == ("copt", "infeasible")
                    for s in solvers
                )
                or any(
                    s["threads"] != 1 or s["status"] in ("optimal", "solsta.optimal")
                    for s in solvers
                )
            ):
                raise ValueError("Invalid solver verdict or input")
            if rebuild and (
                export(cbf, n, m) != row["build"]
                or sha256(cbf.read_bytes()).hexdigest() not in digests
            ):
                raise ValueError(f"Compact CBF rebuild failed at {(n, m)}")
            print(
                f"{n} points, {m} members: compact input checked against {len(shapes)} star orders."
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--rebuild",
        action="store_true",
        help="regenerate the compact models with MOSEK Fusion",
    )
    check(parser.parse_args().rebuild)
