"""Check all 18-point triple-free orders at 145 members and the locked-leaf entropy bound."""

import argparse
from hashlib import sha256
import gzip
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from ground18 import HERE, N, M, ORDERS, LOCKED_GAIN, base, export
from entropy_gain import gain


def check(rebuild=False):
    previous = HERE.parents[1] / "universal145/next18/check.py"
    subprocess.run(
        [sys.executable, "-B", str(previous)] + (["--rebuild"] if rebuild else []),
        check=True,
    )
    eligible, packed = base.screen(N, M, 0)
    ids = [
        i
        for i in eligible
        if i not in packed and 1 <= sum(s > 1 for s in ORDERS[i]) <= 6
    ]
    assert len(eligible) == 340 and len(ids) == 155
    assert gain(N, M) >= LOCKED_GAIN
    r = json.loads(gzip.decompress((HERE / "run.json.gz").read_bytes()))
    assert r["ids"] == ids
    ss = r["solvers"]
    assert len(ss) == 2 and {s["solver"] for s in ss} == {"copt", "mosek"}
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
            path = Path(d) / "group.cbf"
            assert (
                export(path, ids) == r["build"]
                and sha256(path.read_bytes()).hexdigest() == digest
            )
    print(
        "18 points, 145 members, no triples: all 340 eligible orders covered. Both solvers exclude the final group of 155 orders together."
    )


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--rebuild", action="store_true")
    check(ap.parse_args().rebuild)
