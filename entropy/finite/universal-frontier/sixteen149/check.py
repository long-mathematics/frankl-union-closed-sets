"""Replay all six triple counts on 16 points at 149 members."""
import argparse
import gzip
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def verify(rebuild=False, rust=False):
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    rebuild_flags = ["--rebuild"] if rebuild else []
    for filename, flags in [
        ("check_facets.py", ["--rust"] if rust else []),
        ("check_zero.py", rebuild_flags),
        ("one-triple/output_profiles.py", []),
        ("one-triple/check.py", rebuild_flags),
        ("multiple/check.py", []),
    ]:
        subprocess.run([sys.executable, "-B", HERE / filename, *flags], check=True)
    spec = importlib.util.spec_from_file_location("initial_rank", HERE.parents[1] / "rank-extension/check.py")
    rank = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rank)
    with gzip.open(HERE.parent / "rank-certificates.json.gz", "rt") as stream:
        prices = json.load(stream)["16-149-5"]
    rank.verify(16, 149, 5, (), prices)
    print("Five triples: exact contradiction.")
    print("Covered every triple count from zero through five at 16 points and 149 members.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="rebuild every archived numerical input with MOSEK Fusion")
    parser.add_argument("--rust", action="store_true", help="verify the support inequalities with the Rust enumerator")
    args = parser.parse_args()
    verify(args.rebuild, args.rust)
