"""Replay the 141-member frontier and the upper bound on its normalized ground size."""
import argparse
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def run(relative, *args):
    subprocess.run([sys.executable, "-B", HERE / relative, *args], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="regenerate the three new full-order CBF inputs")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run with Python assertions enabled")
    run("../prefix/check.py")
    run("multiple/check.py")
    run("one-triple/check.py")
    run("zero/check.py", *(["--rebuild"] if args.rebuild else []))
    print("Every triple count at 141 members is covered on the three remaining grounds.")
