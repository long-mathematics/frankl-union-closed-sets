"""Verify all triple-free 15-point orders at 153 members and optionally regenerate the input."""

import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
import tempfile

from zero153 import HERE, K, L, M, N, ORDERS, export, gain, inventory


def check(rebuild=False):
    eligible = inventory()
    assert (len(ORDERS), len(eligible), K, L) == (172, 131, 61, 136)
    assert ORDERS[eligible[-1]] == (1,) * 15
    assert gain(N, M) == 508
    r = json.loads(gzip.decompress((HERE / "run.json.gz").read_bytes()))
    assert r["ids"] == eligible and (r["lo"], r["hi"]) == (0, L)
    ss = r["solvers"]
    assert {s["solver"] for s in ss} == {"copt", "mosek"} and len(ss) == 2
    digest = ss[0]["sha256"]
    assert len(digest) == 64 and bytes.fromhex(digest).hex() == digest
    for s in ss:
        assert s["sha256"] == digest and s["threads"] == 1
        if s["solver"] == "copt":
            assert s["status"] == "infeasible"
        else:
            assert (
                s["status"] == "solsta.prim_infeas_cer"
                and s["problem_status"] == "prosta.prim_infeas"
            )
    if rebuild:
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "all.cbf"
            assert (
                export(path, eligible) == r["build"]
                and sha256(path.read_bytes()).hexdigest() == digest
            )
    print(
        "15 points, 153 members, no triples: the omission bound removes 41 orders. All 131 remaining orders, including the antichain, share one COPT- and MOSEK-infeasible input."
    )
    if rebuild:
        print("Regenerated the input and matched its SHA-256 digest.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--rebuild", action="store_true")
    check(ap.parse_args().rebuild)
