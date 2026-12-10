"""Check the three unrestricted triple-free 141-member models and their solver records."""
import argparse
import gzip
from hashlib import sha256
import json
from math import comb
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "zero18"))
from model import mixture, partitions


def read_runs(path):
    return json.loads(gzip.decompress(path.read_bytes()))


def verify_record(row, n, m, path=None, *, both_engines=True):
    orders = list(partitions(n, n-3))
    # In a triple-free normalized minimum the smallest nonempty rank is four.
    capacity = 1 + sum(comb(7, a) for a in range(4, 8))
    if capacity >= (m+1)//2:
        raise ValueError("Insufficient margin for the seven-point omission argument")
    indices = [i for i, shape in enumerate(orders) if max(shape) <= n-8]
    if row["indices"] != indices:
        raise ValueError(f"Incomplete order list on {n} points")
    solvers = row["solvers"]
    digests = {s["sha256"] for s in solvers}
    if len(digests) != 1 or len(bytes.fromhex(next(iter(digests)))) != 32:
        raise ValueError("Expected a common CBF digest")
    if any(s["threads"] != 1 or s["status"] in ("optimal", "solsta.optimal") for s in solvers):
        raise ValueError("Unexpected thread count or conflicting verdict")
    decisive = {s["solver"] for s in solvers
                if (s["solver"], s["status"]) == ("copt", "infeasible") or
                (s["solver"], s["status"], s.get("problem_status")) ==
                ("mosek", "solsta.prim_infeas_cer", "prosta.prim_infeas")}
    if not decisive or (both_engines and decisive != {"copt","mosek"}):
        raise ValueError("Missing a required explicit infeasibility verdict")
    if path is not None:
        metadata = mixture(path, indices, n=n, m=m)
        if metadata != row["build"] or sha256(path.read_bytes()).hexdigest() not in digests:
            raise ValueError(f"Solver-input rebuild mismatch at {(n,m)}")
    print(f"{n} points, {m} members: {len(orders)-len(indices)} large-star exclusions, "
          f"{', '.join(sorted(decisive))} excluded the other {len(indices)} orders in one model.")


def verify(rebuild=False):
    first = read_runs(HERE.parent / "zero18/runs.json.gz")[0]
    if first["model"] != "mixture" or first["counts"] != [0, 121]:
        raise ValueError("Unexpected 18-point model")
    records = [dict(first, points=18, members=141), *read_runs(HERE / "runs.json.gz")]
    if [(r["points"],r["members"]) for r in records] != [(18,141),(19,141),(20,141)]:
        raise ValueError("Expected all three grounds at 141 members")
    with TemporaryDirectory() as dest:
        path = Path(dest) / "full.cbf" if rebuild else None
        for row in records:
            verify_record(row, row["points"], row["members"], path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="use MOSEK Fusion to regenerate the three inputs")
    verify(parser.parse_args().rebuild)
