"""Check the partial 17- and 19-point triple-free inventory at 145 members."""

import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
FRONT = HERE.parents[1]
sys.path.insert(0, str(FRONT / "universal143/zero18"))
from model import mixture, partitions, screen


def verify(rebuild):
    runs = json.loads(gzip.decompress((HERE / "runs.json.gz").read_bytes()))
    if {r["points"] for r in runs} != {17, 19} or any(
        r["members"] != 145 for r in runs
    ):
        raise ValueError("Unexpected case inventory")
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "group.cbf"
        for n in (17, 19):
            eligible, packed = screen(n, 145, 0)
            remaining = set(eligible) - set(packed)
            for r in (r for r in runs if r["points"] == n):
                ids = r["indices"]
                if not ids or len(set(ids)) != len(ids) or not set(ids) <= remaining:
                    raise ValueError("Unexpected or repeated group")
                solvers = r["solvers"]
                hashes = {s["sha256"] for s in solvers}
                if (
                    len(hashes) != 1
                    or len(bytes.fromhex(next(iter(hashes)))) != 32
                    or any(
                        s["threads"] != 1
                        or s["status"] in ("optimal", "solsta.optimal")
                        for s in solvers
                    )
                    or not any(
                        (s["solver"], s["status"]) == ("copt", "infeasible")
                        or (s["solver"], s["status"], s.get("problem_status"))
                        == ("mosek", "solsta.prim_infeas_cer", "prosta.prim_infeas")
                        for s in solvers
                    )
                ):
                    raise ValueError("Insufficient solver evidence")
                if rebuild and (
                    mixture(path, ids, n=n, m=145) != r["build"]
                    or sha256(path.read_bytes()).hexdigest() not in hashes
                ):
                    raise ValueError("Group input mismatch")
                remaining.difference_update(ids)
            print(
                f"{n} points: {len(packed)} packing exclusions, {len(eligible) - len(packed) - len(remaining)} "
                f"further numerical exclusions, {len(remaining)} eligible orders still open."
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true")
    verify(parser.parse_args().rebuild)
