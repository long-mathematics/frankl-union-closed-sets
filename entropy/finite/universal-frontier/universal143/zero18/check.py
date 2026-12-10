"""Verify unrestricted 18-point order coverage and optionally regenerate the conic inputs."""

import argparse
from hashlib import sha256
from pathlib import Path
import gzip
import json
import tempfile

from model import L, M, N, ORDERS, export, marked_masks, mixture, screen
from mark_products import check_histograms

HERE = Path(__file__).resolve().parent


def excludes(record):
    return (record["solver"] == "copt" and record["status"] == "infeasible") or (
        record["solver"] == "mosek"
        and record["status"] == "solsta.prim_infeas_cer"
        and record["problem_status"] == "prosta.prim_infeas"
    )


def check(rebuild=False):
    cases = json.loads(gzip.decompress((HERE / "runs.json.gz").read_bytes()))
    eligible, packed = screen(N, M, 0)
    assert eligible == [i for i, p in enumerate(ORDERS) if max(p) <= N - 8]
    assert len(eligible) == 340 and len(set(packed)) == 171
    check_histograms(N, [ORDERS[i] for i in eligible], marked_masks)
    remaining = set(eligible) - set(packed)
    covered = set()
    decisive_mosek = 0
    with tempfile.TemporaryDirectory() as tmp:
        for index, case in enumerate(cases):
            ids = case["indices"]
            assert ids == sorted(set(ids)) and all(i in eligible for i in ids)
            assert case["counts"] == [0, L]
            if index == 0:
                assert ids == eligible and case["model"] == "mixture"
            else:
                assert set(ids) <= remaining and not covered.intersection(ids)
                covered.update(ids)
            solvers = case["solvers"]
            assert {s["solver"] for s in solvers} == {"copt", "mosek"}
            assert all(
                s["threads"] == 1 and s["sha256"] == case["sha256"] for s in solvers
            )
            assert len(case["sha256"]) == 64 and any(excludes(s) for s in solvers)
            assert all(
                s["status"] not in ("optimal", "solsta.optimal") for s in solvers
            )
            if index and any(s["solver"] == "mosek" and excludes(s) for s in solvers):
                decisive_mosek += 1
            if rebuild:
                path = Path(tmp) / "test.cbf"
                if case["model"] == "mixture":
                    actual = mixture(path, ids)
                else:
                    assert case["model"] in ("group", "fixed") and (
                        case["model"] != "fixed" or len(ids) == 1
                    )
                    actual = export(path, ids, fixed=case["model"] == "fixed")
                assert (
                    actual == case["build"]
                    and sha256(path.read_bytes()).hexdigest() == case["sha256"]
                )
    assert covered == remaining
    print(
        f"All {len(eligible)} eligible orders covered together; independent subgroup coverage has {len(cases) - 1} groups."
    )
    print(f"MOSEK reported primal infeasibility in {decisive_mosek} of those groups.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--rebuild", action="store_true", help="regenerate CBFs and compare SHA-256"
    )
    check(ap.parse_args().rebuild)
