"""Check the weighted empty-set exclusions for all remaining non-antichain orders."""
import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from model import HERE, eligible, export, score

sys.path.insert(0, str(HERE.parents[1] / "universal147/higher"))
from broad import receipts, strict


def check(rebuild):
    records = json.loads(gzip.decompress((HERE / "runs.json.gz").read_bytes()))
    assert [c["n"] for c in records] == [18, 19]
    with TemporaryDirectory() as directory:
        for c in records:
            n = c["n"]
            ids = eligible(n)
            assert c["indices"] == ids and len(ids) == {18: 172, 19: 234}[n]
            assert c["gain"] == score(n)
            assert {s["solver"] for s in c["solvers"] if strict(s)} == {"copt", "mosek"}
            closed, digest = receipts(c["solvers"])
            assert closed
            if rebuild:
                path = Path(directory) / "model.cbf"
                assert export(path, n) == c["build"]
                assert sha256(path.read_bytes()).hexdigest() == digest
            print(f"{n} points: all {len(ids)} surviving non-antichain orders excluded in one input.")
    if rebuild:
        print("Both weighted CBF inputs reproduced with identical dimensions and SHA-256 hashes.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true")
    if not __debug__:
        parser.error("Enable Python assertions")
    check(parser.parse_args().rebuild)
