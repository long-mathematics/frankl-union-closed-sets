"""Verify the 143-member exclusions on every ground left by the prefix and smaller-ground proofs."""

import argparse
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "universal143"
spec = spec_from_file_location("full_order_replay", PREVIOUS / "zero/check.py")
full_order = module_from_spec(spec)
spec.loader.exec_module(full_order)


def check(rebuild=False):
    records = full_order.read_runs(HERE / "zero.json.gz")
    if [(row["points"], row["members"]) for row in records] != [
        (17, 143),
        (19, 143),
        (20, 143),
    ]:
        raise ValueError("Incomplete inventory of full-order models")
    with TemporaryDirectory() as dest:
        path = Path(dest) / "full.cbf" if rebuild else None
        for row in records:
            full_order.verify_record(row, row["points"], 143, path, both_engines=False)
    scripts = [
        (HERE / "four-counts/check.py", ["--rebuild"] if rebuild else []),
        (HERE.parent / "sixteen151/structure/disjoint-stars/check.py", []),
        (PREVIOUS / "interval-multiple/check.py", ["--members", "143"]),
        (HERE.parent / "prefix/check.py", []),
    ]
    for script, args in scripts:
        subprocess.run([sys.executable, "-B", script, *args], check=True)
    print("Every triple count at 143 members is covered on 17 through 20 points.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--rebuild", action="store_true", help="regenerate CBFs with MOSEK Fusion"
    )
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run with Python assertions enabled")
    check(args.rebuild)
