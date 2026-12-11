"""Check every remaining ground and triple count for a 149-member minimum."""
import argparse
import gzip
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def run(script, *args):
    subprocess.run([sys.executable, "-B", HERE / script, *args], check=True)


def primary_evidence():
    # The section checkers establish coverage. Count distinct inputs and the
    # independent decisions on the identical bytes used by each engine.
    sys.path.insert(0, str(HERE.parent / "universal147/higher"))
    from broad import receipts, strict

    seen = set()
    both = 0
    for section in ("outer", "inner", "weighted"):
        with gzip.open(HERE / section / "runs.json.gz", "rt") as stream:
            records = json.load(stream)
        for row in records:
            closed, digest = receipts(row["solvers"])
            decisive = {s["solver"] for s in row["solvers"] if strict(s)}
            if not closed or digest in seen or "mosek" not in decisive:
                raise ValueError("Unexpected or duplicate numerical result")
            seen.add(digest)
            both += "copt" in decisive
    if len(seen) != 103:
        raise ValueError(f"Expected 103 different primary inputs, found {len(seen)}")
    print(f"MOSEK excluded all {len(seen)} primary inputs. COPT independently excluded {both}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="regenerate the 103 new primary CBF inputs")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Enable Python assertions")
    run("../prefix/check.py")
    run("../sixteen151/structure/disjoint-stars/higher.py", "--members", "149")
    run("../universal143/interval-multiple/check.py", "--members", "149")
    run("../universal147/higher/broad.py")
    for section in ("outer", "inner", "weighted"):
        run(f"{section}/check.py", *(["--rebuild"] if args.rebuild else []))
    primary_evidence()
    print("149 members excluded on every remaining ground. Deleting a minimal row excludes 150.")
