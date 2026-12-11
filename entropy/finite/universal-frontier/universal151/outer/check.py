"""Check the triple-free antichain orders on 17 and 20 points at 149 members."""

import argparse
from hashlib import sha256
import gzip
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "universal147/higher"))
from broad import receipts, strict
from anchor import export as four_set
from ground19 import export as ordinary, partitions
from two_points import export as two_point

M = 149
GROUNDS = (17, 20)


def build(path, r):
    n, mode, args = r["n"], r["mode"], r["args"]
    if mode == "plain":
        index = list(partitions(n, n - 3)).index((1,) * n)
        return ordinary(path, [index], n=n, members=M, low=args[0], high=args[1])
    if mode == "anchor":
        return four_set(path, n, M, *args)
    return two_point(path, n, M, *args)


def contains(case, q, degree, score):
    args = case["args"]
    if case["mode"] in ("plain", "anchor"):
        return args[0] <= q <= args[1]
    if not (args[0] <= degree <= args[1] and args[2] <= q <= args[3]):
        return False
    return len(args) == 4 or ((score >= args[4]) == args[5])


def validate_case(r):
    n, mode, args = r["n"], r["mode"], r["args"]
    if n not in GROUNDS or mode not in ("plain", "anchor", "split"):
        raise ValueError("Unexpected ground or model")
    if mode == "split":
        if len(args) not in (4, 6):
            raise ValueError("Unexpected split parameters")
        low, high, q0, q1 = args[:4]
        if not all(type(x) is int for x in args[:4]) or not 2 <= low <= high <= 74 - n:
            raise ValueError("Invalid minimum residual degree interval")
        if len(args) == 6 and (
            q0 < 1
            or high != 74 - n
            or type(args[4]) is not int
            or type(args[5]) is not bool
        ):
            raise ValueError("Invalid two-point profile split")
    else:
        if len(args) != 2 or not all(type(x) is int for x in args):
            raise ValueError("Invalid four-set range")
        q0, q1 = args
        if mode == "anchor" and q0 < 1:
            raise ValueError("Anchor does not exist in the zero-count case")
    if not 0 <= q0 <= q1 <= M - n - 2:
        raise ValueError("Invalid four-set range")
    if {s["solver"] for s in r["solvers"]} != {"mosek", "copt"}:
        raise ValueError("Missing cross-solver report")
    closed, digest = receipts(r["solvers"])
    if not closed:
        raise ValueError("No explicit infeasibility decision")
    return digest


def check(rebuild=False):
    data = json.loads(gzip.decompress((HERE / "runs.json.gz").read_bytes()))
    seen = set()
    with TemporaryDirectory() as temp:
        path = Path(temp) / "case.cbf"
        for r in data:
            digest = validate_case(r)
            if digest in seen:
                raise ValueError("Repeated input digest")
            seen.add(digest)
            if rebuild and (
                build(path, r) != r["build"]
                or sha256(path.read_bytes()).hexdigest() != digest
            ):
                raise ValueError(
                    f"Input changed for {r['n']}, {r['mode']}, {r['args']}"
                )
    for n in GROUNDS:
        cases = [r for r in data if r["n"] == n]
        thresholds = sorted({r["args"][4] for r in cases if len(r["args"]) == 6})
        # The score is an integer. These test values cover every interval on which
        # all of the branch predicates are constant, including both exterior rays.
        samples = [thresholds[0] - 1, *thresholds] if thresholds else [0]
        for q in range(M - n - 1):
            for degree in range(2, 75 - n):
                for score in samples:
                    if not any(contains(r, q, degree, score) for r in cases):
                        raise ValueError(f"Uncovered case {(n, q, degree, score)}")
        both = sum(
            len({s["solver"] for s in r["solvers"] if strict(s)}) == 2 for r in cases
        )
        print(
            f"{n} points, 149 members: {len(cases)} numerical inputs cover the antichain. Both engines report infeasibility on {both} inputs."
        )
    if rebuild:
        print(f"All {len(data)} model dimensions and SHA-256 digests regenerated.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--rebuild", action="store_true")
    check(ap.parse_args().rebuild)
