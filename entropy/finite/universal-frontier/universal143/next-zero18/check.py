"""Validate the 18-point, 143-member triple-free coverage and optionally rebuild its inputs."""

import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
import tempfile

from model import L, M, N, ORDERS, export, fixed, screen

HERE = Path(__file__).resolve().parent


def excludes(solver):
    return (solver["solver"] == "copt" and solver["status"] == "infeasible") or (
        solver["solver"] == "mosek"
        and solver["status"] == "solsta.prim_infeas_cer"
        and solver["problem_status"] == "prosta.prim_infeas"
    )


def check(rebuild=False):
    eligible, eliminated = screen(N, M, 0)
    assert eligible == [i for i, shape in enumerate(ORDERS) if max(shape) <= N - 8]
    assert len(eligible) == 340 and len(set(eliminated)) == 167
    survivors = set(eligible) - set(eliminated)
    cases = json.loads(gzip.decompress((HERE / "runs.json.gz").read_bytes()))
    assert cases and len({r["sha256"] for r in cases}) == len(cases)
    covered = {i: set() for i in survivors}
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "model.cbf"
        for case in cases:
            ids = case["indices"]
            assert ids and ids == sorted(set(ids)) and set(ids) <= survivors
            assert case["model"] == "group" or (
                case["model"] == "fixed" and len(ids) == 1
            )
            lo, hi = case["counts"]
            assert type(lo) is int and type(hi) is int and 0 <= lo <= hi <= L
            digest = case["sha256"]
            assert len(digest) == 64 and digest == bytes.fromhex(digest).hex()
            solvers = case["solvers"]
            assert solvers and all(
                s["sha256"] == digest and s["threads"] == 1 for s in solvers
            )
            assert all(s["solver"] in ("copt", "mosek") for s in solvers)
            assert not any(
                s["status"]
                in (
                    "optimal",
                    "solsta.optimal",
                    "solsta.prim_feas",
                    "solsta.prim_and_dual_feas",
                )
                for s in solvers
            )
            assert any(excludes(s) for s in solvers)
            for i in ids:
                covered[i].update(range(lo, hi + 1))
            if rebuild:
                if case["model"] == "group":
                    actual = export(path, ids, lo, hi)
                else:
                    actual = fixed(path, ids[0], lo, hi)
                assert (
                    actual == case["build"]
                    and sha256(path.read_bytes()).hexdigest() == digest
                ), (ids, lo, hi)
    assert L == 123 and all(qs == set(range(L + 1)) for qs in covered.values())
    print(
        f"18 points, 143 members, no triples: {len(eliminated)} exact packing exclusions and {len(cases)} conic inputs covering every four-count for {len(survivors)} further orders."
    )
    if rebuild:
        print(f"Regenerated and matched {len(cases)} SHA-256 digests.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--rebuild",
        action="store_true",
        help="rebuild each CBF and check its recorded SHA-256",
    )
    check(parser.parse_args().rebuild)
