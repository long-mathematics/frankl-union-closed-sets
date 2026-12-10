"""Verify coverage of the triple-free orders and optionally rebuild the conic inputs."""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
import json
from math import comb
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "fixed-orders"))
from model import ORDERS, base_rows, export
from conic_build import simplify


def verify(rebuild=False):
    if len(ORDERS) != 227:
        raise ValueError("Unexpected partition count")
    # Any star of size >8 has a marked omission with at most seven elements.
    # All rows avoiding its center are contained in that omission.
    avoiding = 1 + sum(comb(7, k) for k in range(4, 8))
    if avoiding >= 75:
        raise ValueError("Seven-point capacity does not exclude the omission")
    covered = {i for i, shape in enumerate(ORDERS) if max(shape) > 8}
    outcomes = Counter()
    records = json.loads(gzip.decompress((HERE / "zero.json.gz").read_bytes()))
    with tempfile.TemporaryDirectory() as dest:
        model = Path(dest) / "model.cbf"
        for row in records:
            i = row["order"]
            if not 0 <= i < len(ORDERS) or i in covered:
                raise ValueError("Invalid or repeated order")
            if row.get("integer_presolve"):
                try:
                    simplify(base_rows(ORDERS[i], 0, 131))
                except ValueError as err:
                    if str(err) != "integer presolve contradiction":
                        raise
                else:
                    raise ValueError(f"Presolve failed to reproduce order {i}")
                outcomes["integer presolve"] += 1
            else:
                sols = row["solvers"]
                hashes = {r["sha256"] for r in sols}
                if len(hashes) != 1 or len(bytes.fromhex(next(iter(hashes)))) != 32:
                    raise ValueError("Inconsistent input hashes")
                if any(r["threads"] != 1 or r["status"] in ("optimal", "solsta.optimal") for r in sols):
                    raise ValueError("Unexpected solver result")
                proofs = [r for r in sols if (r["solver"],r["status"]) == ("copt","infeasible") or
                          (r["solver"],r["status"],r.get("problem_status")) ==
                          ("mosek","solsta.prim_infeas_cer","prosta.prim_infeas")]
                if not proofs:
                    raise ValueError(f"No infeasibility verdict for order {i}")
                outcomes[proofs[0]["solver"]] += 1
                if rebuild:
                    export(model, i, 0, 131)
                    if sha256(model.read_bytes()).hexdigest() not in hashes:
                        raise ValueError(f"Input digest mismatch for order {i}")
            covered.add(i)

    # These independently checked packages handle the remaining eighteen orders.
    subprocess.run([sys.executable, "-B", HERE / "fixed-orders/check.py",
                    *(["--rebuild"] if rebuild else [])], check=True)
    subprocess.run([sys.executable, "-B", HERE.parent / "marked/stress149/union-counts/check.py"], check=True)
    hard_records = json.loads(gzip.decompress((HERE / "fixed-orders/runs.json.gz").read_bytes()))
    hard_orders = {r["order"] for r in hard_records}
    two_dimers = ORDERS.index((2, 2) + (1,) * 12)
    if two_dimers in hard_orders:
        raise ValueError("Repeated two-dimer case")
    remaining = hard_orders | {two_dimers}
    if covered & remaining or covered | remaining != set(range(227)):
        raise ValueError("Incomplete or overlapping coverage")
    print(f"Zero triples: all 227 orders covered. Unrestricted model outcomes: {dict(outcomes)}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="regenerate numerical inputs with MOSEK Fusion")
    verify(parser.parse_args().rebuild)
