"""Check partial numerical coverage at 18 points, 145 members and zero triples."""

import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "universal143/next-zero18"))
from model import N, ORDERS, export, fixed, screen

M = 145
L = M - N - 2


def excluded(s):
    return (s["solver"] == "copt" and s["status"] == "infeasible") or (
        s["solver"] == "mosek"
        and s["status"] == "solsta.prim_infeas_cer"
        and s["problem_status"] == "prosta.prim_infeas"
    )


def check(rebuild=False):
    eligible, packed = screen(N, M, 0)
    assert eligible == [i for i, p in enumerate(ORDERS) if max(p) <= N - 8]
    assert len(eligible) == 340 and len(set(packed)) == 167
    surviving = set(eligible) - set(packed)
    target = {i for i in surviving if sum(s > 1 for s in ORDERS[i]) in (0, 7, 8, 9)}
    covered = {i: set() for i in target}
    cases = json.loads(gzip.decompress((HERE / "runs.json.gz").read_bytes()))
    assert len({r["sha256"] for r in cases}) == len(cases)
    controls = set()
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "model.cbf"
        for r in cases:
            ids, (lo, hi), digest = r["indices"], r["counts"], r["sha256"]
            assert ids and sorted(set(ids)) == ids and set(ids) <= surviving
            assert r["model"] == "group" or r["model"] == "fixed" and len(ids) == 1
            assert type(lo) is int and type(hi) is int and 0 <= lo <= hi <= L
            assert len(digest) == 64 and bytes.fromhex(digest).hex() == digest
            ss = r["solvers"]
            assert ss and all(
                s["solver"] in ("copt", "mosek")
                and s["threads"] == 1
                and s["sha256"] == digest
                for s in ss
            )
            feasible = any(
                s["status"]
                in (
                    "optimal",
                    "solsta.optimal",
                    "solsta.prim_feas",
                    "solsta.prim_and_dual_feas",
                )
                for s in ss
            )
            infeasible = any(excluded(s) for s in ss)
            if r["purpose"] == "coverage":
                assert infeasible and not feasible and set(ids) <= target
                for i in ids:
                    covered[i].update(range(lo, hi + 1))
            else:
                assert (
                    r["purpose"] == "feasible-control"
                    and feasible
                    and not infeasible
                    and len(ids) == 1
                )
                controls.add((ids[0], lo, hi))
            if rebuild:
                if r["model"] == "group":
                    actual = export(path, ids, lo, hi, members=M)
                else:
                    actual = fixed(path, ids[0], lo, hi, members=M)
                assert (
                    actual == r["build"]
                    and sha256(path.read_bytes()).hexdigest() == digest
                ), (ids, lo, hi)
    assert ORDERS[380] == (1,) * 18 and ORDERS[378] == (2, 2) + (1,) * 14
    assert controls == {(380, 16, 18), (378, 18, 18)}
    assert len(covered) == 18 and all(
        qs == set(range(L + 1)) for qs in covered.values()
    )
    print(
        "18 points, 145 members, no triples: 167 exact packing exclusions and 18 further orders covered numerically. This check leaves 155 eligible orders open."
    )
    if rebuild:
        print(f"Regenerated all {len(cases)} inputs, including two feasible controls.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--rebuild",
        action="store_true",
        help="regenerate CBFs and check their SHA-256 digests",
    )
    check(parser.parse_args().rebuild)
