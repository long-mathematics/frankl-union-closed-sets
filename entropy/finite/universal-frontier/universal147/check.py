"""Verify the final three 145-member grounds and the smaller and larger ground reductions."""
import argparse
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def run(relative, *args):
    subprocess.run([sys.executable, "-B", HERE / relative, *args], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="also regenerate the numerical models with MOSEK Fusion")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run with assertions enabled")
    run("check_outputs.py")
    for n in (17,18,19):
        run(f"ground{n}/check.py", *(["--rebuild"] if args.rebuild else []))
    run("../universal145/next20/check.py")
    run("../sixteen151/structure/disjoint-stars/higher.py", "--members", "145")
    run("../universal143/interval-multiple/check.py", "--members", "145")
    run("../prefix/check.py")
    print("All 145-member grounds and triple counts left by the earlier universal and 16-point bounds are covered.")
