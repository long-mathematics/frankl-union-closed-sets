"""Check the six-way cover of the 19-point antichain at 147 members."""
import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from broad import receipts
from ground19 import export as ordinary, partitions
from anchor import export as anchored
from two_points import export as pair_model, profiles

N, M = 19, 147


def verify(rebuild):
    records = json.loads(gzip.decompress((HERE / "runs.json.gz").read_bytes()))
    expected = [("count",[0,0]), ("anchored",[1,13]), ("anchored",[19,126]),
                ("degree",[2,52,14,18]), ("covvalid",[225,0,14,18]), ("covvalid",[225,1,14,18])]
    if [(r["model"],r["args"]) for r in records] != expected:
        raise ValueError("Incomplete antichain partition")
    table = profiles(N,M,53,54)
    if not any(score < 225 for score in table.values()) or not any(score >= 225 for score in table.values()):
        raise ValueError("Trivial entropy split")
    index = list(partitions(N,N-3)).index((1,)*N)
    with TemporaryDirectory() as directory:
        path = Path(directory) / "antichain.cbf"
        for record in records:
            closed, digest = receipts(record["solvers"])
            if not closed:
                raise ValueError("Missing infeasibility evidence")
            if rebuild:
                mode, args = record["model"], record["args"]
                if mode == "count":
                    built = ordinary(path,[index],n=N,members=M,low=0,high=0)
                elif mode == "anchored":
                    built = anchored(path,N,M,*args)
                elif mode == "degree":
                    built = pair_model(path,N,M,*args)
                else:
                    threshold, large, lo, hi = args
                    built = pair_model(path,N,M,53,54,lo,hi,threshold,bool(large))
                if built != record["build"] or sha256(path.read_bytes()).hexdigest() != digest:
                    raise ValueError(f"Wrong input for {mode} {args}")
    print("Six numerical inputs cover all 127 four-counts in the 19-point, 147-member antichain.")
    if rebuild:
        print("All six CBF digests and model dimensions match.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--rebuild", action="store_true")
    verify(ap.parse_args().rebuild)
