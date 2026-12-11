"""Verify the five-input cover of the 18-point, 147-member antichain."""

import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from anchor import export as anchored
from broad import receipts
from ground19 import export as ordinary, partitions
from two_points import export as split, profiles

N, M = 18, 147


def verify(rebuild=False):
    expected = [
        ("ordinary", [0, 14]),
        ("anchor", [20, 127]),
        ("degree", [2, 53, 15, 19]),
        ("pair", [54, 55, 15, 19, 195, False]),
        ("pair", [54, 55, 15, 19, 195, True]),
    ]
    records = json.loads(gzip.decompress((HERE / "runs.json.gz").read_bytes()))
    if [(r["model"], r["args"]) for r in records] != expected:
        raise ValueError("Incomplete degree, four-count or entropy split")
    index = list(partitions(N, N - 3)).index((1,) * N)
    table = profiles(N, M, 54, 55)
    if not any(g < 195 for g in table.values()) or not any(
        g >= 195 for g in table.values()
    ):
        raise ValueError("The finite pair-profile split is empty on one side")
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "rank.cbf"
        for r in records:
            solvers = r["solvers"]
            if {s["solver"] for s in solvers} != {"copt", "mosek"}:
                raise ValueError("Missing second-engine report")
            closed, digest = receipts(solvers)
            if not closed:
                raise ValueError("Missing a decisive primal-infeasibility status")
            if rebuild:
                mode, args = r["model"], r["args"]
                if mode == "ordinary":
                    md = ordinary(
                        path, [index], n=N, members=M, low=args[0], high=args[1]
                    )
                elif mode == "anchor":
                    md = anchored(path, N, M, *args)
                else:
                    md = split(path, N, M, *args)
                if md != r["build"] or sha256(path.read_bytes()).hexdigest() != digest:
                    raise ValueError(
                        f"Archived model does not reproduce for {mode} {args}"
                    )
    print(
        "Five inputs cover the entire triple-free 18-point antichain at 147 members, including all 128 four-set counts."
    )
    if rebuild:
        print("All five model dimensions and SHA-256 digests regenerated.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--rebuild", action="store_true")
    verify(ap.parse_args().rebuild)
