"""Check the triple-free partition inventory at 143, 145 and 147 members."""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
import importlib.util
import json
from math import comb
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
FRONTIER = HERE.parent
sys.path.insert(0, str(FRONTIER / "sixteen149/fixed-orders"))
from model import ORDERS, base_rows, export as fixed_export
from local import export as group_export
from conic_build import simplify

spec = importlib.util.spec_from_file_location("group_audit", FRONTIER / "grouped-cones/check.py")
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)

SIZES = (143, 145, 147)


def check_marks(indices):
    layers = [audit.mark_layers(ORDERS[i]) for i in indices]
    shared = [b for b in range(3, 17) if len({len(layer[b]) for layer in layers}) == 1]
    histogram = audit.mark_histogram(layers[0], shared)
    if any(audit.mark_histogram(layer, shared) != histogram for layer in layers[1:]):
        raise ValueError("The grouped orders do not share the indicated marked Gram matrix")


def check_solvers(solvers):
    hashes = {s["sha256"] for s in solvers}
    if len(hashes) != 1 or len(bytes.fromhex(next(iter(hashes)))) != 32:
        raise ValueError("Invalid or inconsistent CBF hash")
    if any(s["threads"] != 1 or s["status"] in ("optimal", "solsta.optimal") for s in solvers):
        raise ValueError("Unexpected thread count or conflicting solver verdict")
    excluded = any((s["solver"], s["status"]) == ("copt", "infeasible") or
                   (s["solver"], s["status"], s.get("problem_status")) ==
                   ("mosek", "solsta.prim_infeas_cer", "prosta.prim_infeas") for s in solvers)
    if not excluded:
        raise ValueError("No explicit infeasibility verdict")
    return hashes.pop()


def verify(rebuild, use_packing=False):
    records = json.loads(gzip.decompress((HERE / "zero.json.gz").read_bytes()))
    if len(ORDERS) != 227 or len(set(ORDERS)) != len(ORDERS):
        raise ValueError("Unexpected partition count")
    # With no triples a marked omission of size at most seven cannot contain
    # all the rows that avoid its distinguished point.
    capacity = 1 + sum(comb(7, a) for a in range(4, 8))
    large = {i for i, p in enumerate(ORDERS) if max(p) > 8}
    if len(large) != 41 or any(capacity >= (m + 1)//2 for m in SIZES):
        raise ValueError("Large-star exclusion failed")
    covered = {m: large.copy() for m in SIZES}
    packed = {m: set() for m in SIZES}
    if use_packing:
        sys.path.insert(0, str(HERE / "structure"))
        from packing import screen
        packed = {m: set(screen(16, m, 0)[1]) for m in SIZES}
    packing_only = Counter()
    counts = Counter()
    with tempfile.TemporaryDirectory() as dest:
        path = Path(dest) / "group.cbf"
        for row in records:
            m, ids = row["members"], row["indices"]
            if m not in SIZES or not ids or len(set(ids)) != len(ids):
                raise ValueError("Invalid size or empty/repeated group")
            if not set(ids) <= set(range(208)) or covered[m].intersection(ids):
                raise ValueError("Invalid or repeated order")
            if set(ids) <= packed[m]:
                covered[m].update(ids)
                packing_only[m] += 1
                continue
            if len(ids) > 1:
                check_marks(ids)
            if row.get("integer_presolve"):
                if len(ids) != 1:
                    raise ValueError("Expected a fixed-order integer presolve")
                try:
                    simplify(base_rows(ORDERS[ids[0]], 0, m-18, members=m))
                except ValueError as error:
                    if str(error) != "integer presolve contradiction":
                        raise
                else:
                    raise ValueError("Integer presolve contradiction did not replay")
            else:
                digest = check_solvers(row["solvers"])
                if rebuild:
                    if len(ids) == 1:
                        fixed_export(path, ids[0], 0, m-18, members=m)
                    else:
                        group_export(path, 0, ids, members=m)
                    if sha256(path.read_bytes()).hexdigest() != digest:
                        raise ValueError(f"CBF hash mismatch at size {m}, orders {ids}")
            covered[m].update(ids)
            counts[m] += 1
    subprocess.run([sys.executable, "-B", HERE / "zero-high/check.py",
                    *(["--rebuild"] if rebuild else [])], check=True)
    for m in SIZES:
        if covered[m] != set(range(208)):
            raise ValueError(f"Incomplete zero-triple coverage at {m} members")
        print(f"{m} members, zero triples: 41 large-star exclusions, {counts[m]} "
              f"models plus {packing_only[m]} packing-only groups covering 167 orders, "
              "and 19 further fixed-order exclusions.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="regenerate the archived CBF inputs")
    parser.add_argument("--packing", action="store_true", help="use the exact packing test wherever it covers a whole group")
    args = parser.parse_args()
    verify(args.rebuild, args.packing)
