"""Verify every normalized 17-point order and triple count at 141 members."""
import argparse
import gzip
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "structure"), str(HERE.parent)]
from packing import screen
from zero import ORDERS, constraints, export
from conic_build import simplify

spec = spec_from_file_location("current_zero_checker", HERE.parent / "check_zero.py")
zero_checker = module_from_spec(spec)
spec.loader.exec_module(zero_checker)


def verify(rebuild=False):
    eligible, packed = screen(17, 141, 0)
    if len(ORDERS) != 293 or len(eligible) != 252 or len(packed) != 130:
        raise ValueError("Unexpected partition or packing count")
    wanted = set(eligible) - set(packed)
    records = json.loads(gzip.decompress((HERE / "zero.json.gz").read_bytes()))
    if len(records) != len(wanted) or {r["index"] for r in records} != wanted:
        raise ValueError("Incomplete fixed-order coverage")
    with tempfile.TemporaryDirectory() as dest:
        path = Path(dest) / "order.cbf"
        for row in records:
            i = row["index"]
            if row.get("exact"):
                try:
                    simplify(constraints(ORDERS[i]))
                except ValueError as err:
                    if str(err) != "integer presolve contradiction":
                        raise
                else:
                    raise ValueError("Integer contradiction did not replay")
            else:
                digest = zero_checker.check_solvers(row["solvers"])
                if rebuild:
                    export(path, i)
                    if sha256(path.read_bytes()).hexdigest() != digest:
                        raise ValueError(f"Input hash mismatch for order {i}")
    print("Zero triples: covered 41 large-star orders, 130 by exact packing and 122 fixed orders.")
    subprocess.run([sys.executable, "-B", HERE.parent / "one-triple/disjoint-cube/check.py",
                    *(["--rebuild"] if rebuild else [])], check=True)
    subprocess.run([sys.executable, "-B", HERE / "multiple/check.py"], check=True)
    print("Every triple count at 17 points and 141 members is covered.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="rebuild the conic inputs with MOSEK Fusion")
    verify(parser.parse_args().rebuild)
