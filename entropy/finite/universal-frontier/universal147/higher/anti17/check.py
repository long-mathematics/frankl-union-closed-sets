"""Verify every four-set count in the 17-point, 147-member antichain."""

import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from anchor import export as anchored
from ground19 import export as ordinary
from star_orders import partitions

N, M = 17, 147
L = M - N - 2


def strict(s):
    return (
        s["solver"] == "copt"
        and s["status"] == "infeasible"
        or s["solver"] == "mosek"
        and s["status"] == "solsta.prim_infeas_cer"
        and s["problem_status"] == "prosta.prim_infeas"
    )


def verify(rebuild=False):
    with gzip.open(HERE / "runs.json.gz", "rt") as stream:
        data = json.load(stream)
    antichain = list(partitions(N, N - 3)).index((1,) * N)
    missing = set(range(L + 1))
    seen = set()
    with TemporaryDirectory() as temporary:
        path = Path(temporary) / "antichain.cbf"
        for case in [*data["closed"], data["control"]]:
            lo, hi, mode = case["low"], case["high"], case["model"]
            assert type(lo) is int and type(hi) is int and 0 <= lo <= hi <= L
            assert (mode == "four" and lo >= 1) or (mode == "plain" and lo == hi == 0)
            assert (lo, hi) not in seen
            seen.add((lo, hi))
            solves = case["solves"]
            assert all(
                s["threads"] == 1 and s["sha256"] == case["sha256"] for s in solves
            )
            assert len(bytes.fromhex(case["sha256"])) == 32
            if case is data["control"]:
                assert (lo, hi) == (16, 23) and any(
                    s["status"] in ("optimal", "solsta.optimal") for s in solves
                )
                assert not any(strict(s) for s in solves)
            else:
                assert solves and any(strict(s) for s in solves)
                assert all(
                    s["status"] not in ("optimal", "solsta.optimal") for s in solves
                )
                covered = set(range(lo, hi + 1))
                assert covered <= missing
                missing -= covered
            if rebuild:
                b = (
                    anchored(path, N, M, lo, hi)
                    if mode == "four"
                    else ordinary(path, [antichain], n=N, members=M, low=lo, high=hi)
                )
                assert (
                    b == case["build"]
                    and sha256(path.read_bytes()).hexdigest() == case["sha256"]
                ), (lo, hi)
    assert not missing and len(data["closed"]) == 6
    print(
        "All 129 four-set counts covered on 17 points at 147 members in the antichain order."
    )
    if rebuild:
        print(
            "All six exclusions and the wider-interval control regenerate with identical input hashes."
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true")
    verify(parser.parse_args().rebuild)
