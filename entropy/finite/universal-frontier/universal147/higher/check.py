"""Replay the ground and triple-count coverage for excluding a 147-member minimum."""
import argparse
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def run(script, *args):
    subprocess.run([sys.executable, "-B", HERE / script, *args], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="regenerate the numerical inputs")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Enable Python assertions")
    for script in ("broad.py", "anti17/check.py", "anti18/check.py", "anti19/check.py"):
        run(script, *(["--rebuild"] if args.rebuild else []))
    run("../../sixteen151/structure/disjoint-stars/higher.py", "--members", "147")
    run("../../universal143/interval-multiple/check.py", "--members", "147")
    run("../../prefix/check.py")
    print("All 147-member cases left by the universal 147 and sixteen-point bounds are excluded.")
