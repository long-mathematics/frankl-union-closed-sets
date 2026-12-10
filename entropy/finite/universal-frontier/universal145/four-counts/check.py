"""Verify all 18-point, 143-member triple-free orders using eleven count windows."""

import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from windows import L, N, M, screen, write_model

HERE = Path(__file__).resolve().parent


def check(rebuild):
    eligible, packed = screen(N, M, 0)
    expected = set(eligible) - set(packed)
    covered = {i: set() for i in expected}
    records = json.loads(gzip.decompress((HERE / "runs.json.gz").read_bytes()))
    if (len(eligible), len(packed), len(records)) != (340, 167, 11):
        raise ValueError("Unexpected packing or window inventory")
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "window.cbf"
        for r in records:
            ids, lo, hi = r["indices"], r["low"], r["high"]
            if (
                not 0 <= lo <= hi <= L
                or not ids
                or len(set(ids)) != len(ids)
                or not set(ids) <= expected
            ):
                raise ValueError("Invalid order group or range")
            counts = set(range(lo, hi + 1))
            for i in ids:
                if counts & covered[i]:
                    raise ValueError("Overlapping count windows")
                covered[i].update(counts)
            solvers = r["solvers"]
            hashes = {s["sha256"] for s in solvers}
            if (
                len(hashes) != 1
                or len(bytes.fromhex(next(iter(hashes)))) != 32
                or any(
                    s["threads"] != 1 or s["status"] in ("optimal", "solsta.optimal")
                    for s in solvers
                )
                or not any(
                    (s["solver"], s["status"]) == ("copt", "infeasible")
                    or (s["solver"], s["status"], s.get("problem_status"))
                    == ("mosek", "solsta.prim_infeas_cer", "prosta.prim_infeas")
                    for s in solvers
                )
            ):
                raise ValueError("Invalid numerical verdict")
            if rebuild and (
                write_model(path, ids, lo, hi) != r["build"]
                or sha256(path.read_bytes()).hexdigest() not in hashes
            ):
                raise ValueError(f"Input mismatch in window {lo} to {hi}")
    if any(c != set(range(L + 1)) for c in covered.values()):
        raise ValueError("Incomplete four-count coverage")
    print(f"Eleven inputs cover all {len(covered) * (L + 1)} order / four-count pairs.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--rebuild",
        action="store_true",
        help="regenerate CBFs and check their SHA-256s",
    )
    check(parser.parse_args().rebuild)
