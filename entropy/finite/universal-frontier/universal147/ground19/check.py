"""Recompute the entropy gain, check coverage and optionally rebuild both inputs."""
import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from ground19 import L, M, N, ORDERS, export, gain, screen

HERE = Path(__file__).resolve().parent


def verify(rebuild):
    eligible, packed = screen(N, M, 0)
    if (len(ORDERS), len(eligible), len(packed)) != (486, 445, 257):
        raise ValueError("Wrong partition or packing inventory")
    if eligible != [i for i, p in enumerate(ORDERS) if max(p) <= N - 8]:
        raise ValueError("Incorrect omission size filter")
    if gain(N, M) != 479:
        raise ValueError("Incorrect entropy correction")
    survivors = set(eligible) - set(packed)
    other = sorted(i for i in survivors if max(ORDERS[i]) > 1)
    antichain = [i for i in sorted(survivors) if max(ORDERS[i]) == 1]
    cases = json.loads(gzip.decompress((HERE / "runs.json.gz").read_bytes()))
    if len(other) != 187 or len(antichain) != 1 or [c["indices"] for c in cases] != [other, antichain]:
        raise ValueError("Incomplete coverage")
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "group.cbf"
        for c in cases:
            reports = c["solvers"]
            if len(reports) != 2 or any(s["threads"] != 1 for s in reports):
                raise ValueError("Wrong number of independent solver reports or threads")
            statuses = {(s["solver"], s["status"], s.get("problem_status")) for s in reports}
            if statuses != {("copt", "infeasible", None), ("mosek", "solsta.prim_infeas_cer", "prosta.prim_infeas")}:
                raise ValueError("Expected both strict infeasibility statuses")
            digests = {s["sha256"] for s in reports}
            if len(digests) != 1 or len(bytes.fromhex(next(iter(digests)))) != 32:
                raise ValueError("Mismatched CBF digest")
            if rebuild:
                built = export(path, c["indices"])
                if built != c["build"] or sha256(path.read_bytes()).hexdigest() not in digests:
                    raise ValueError("Rebuilt CBF mismatch")
    print(f"19 points, 145 members, no triples: 257 packing exclusions and 188 further orders covered at every four-count 0..{L}.")
    print("Verified entropy gain 479 and two matching pairs of strict MOSEK/COPT infeasibility reports.")
    if rebuild:
        print("Regenerated both models and matched every recorded SHA-256.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true")
    verify(parser.parse_args().rebuild)
