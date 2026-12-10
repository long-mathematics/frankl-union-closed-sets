"""Check the triple-free order indices 208 through 226 at three odd sizes."""
import argparse
from hashlib import sha256
import gzip
import json
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "sixteen149/fixed-orders"))
from model import ORDERS, export

SIZES = (143, 145, 147)
INDICES = range(208, 227)


def excluded(solver):
    return (solver["solver"] == "copt" and solver["status"] == "infeasible") or (
        solver["solver"] == "mosek" and solver["status"] == "solsta.prim_infeas_cer"
        and solver["problem_status"] == "prosta.prim_infeas")


def check(rebuild):
    rows = json.loads(gzip.decompress((HERE / "runs.json.gz").read_bytes()))
    remaining = {(m, i) for m in SIZES for i in INDICES}
    agreed = 0
    with tempfile.TemporaryDirectory() as directory:
        for row in rows:
            m, i = row["members"], row["order"]
            assert (m, i) in remaining and row["parts"] == list(ORDERS[i])
            assert row["counts"] == [0, m-18]
            statuses = row["solvers"]
            assert all(s["threads"] == 1 for s in statuses)
            assert {s["solver"] for s in statuses} == {"copt", "mosek"}
            assert any(excluded(s) and s["solver"] == "mosek" for s in statuses)
            agreed += any(excluded(s) and s["solver"] == "copt" for s in statuses)
            assert all(s["status"] not in ("optimal", "solsta.optimal") for s in statuses)
            hashes = {s["sha256"] for s in statuses}
            assert len(hashes) == 1 and len(next(iter(hashes))) == 64
            if rebuild:
                path = Path(directory) / "model.cbf"
                export(path, i, 0, m-18, members=m)
                assert sha256(path.read_bytes()).hexdigest() in hashes, (m, i)
            remaining.remove((m, i))
    assert not remaining
    print(f"Verified {len(rows)} MOSEK exclusions. COPT independently excludes {agreed} on identical inputs.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="regenerate and hash all CBF inputs")
    check(parser.parse_args().rebuild)
