"""Verify the frequency-cap exclusions and optionally regenerate the numerical inputs."""
import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from model import M, export, grouped

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from broad import receipts, verify as verify_broad
from ground19 import partitions, screen


def verify(rebuild):
    records = json.loads(gzip.decompress((HERE / "runs.json.gz").read_bytes()))
    allowed = records["saturation_cap"]
    if allowed != 4 or records["previous_nonantichains"] != [17,20]:
        raise ValueError("Unexpected limit on exceptions")
    verify_broad(False)
    remaining = {}
    for n in range(17,21):
        eligible, packed = screen(n, M, 0)
        remaining[n] = set(eligible) - set(packed)
    for n in records["previous_nonantichains"]:
        # Broad receipts already exclude every non-antichain at 149 on these grounds.
        if n not in (17,20):
            raise ValueError("No such prior all-order exclusion")
        orders = list(partitions(n,n-3))
        remaining[n] = {i for i in remaining[n] if max(orders[i]) == 1}
    sparse = set()
    with TemporaryDirectory() as directory:
        path = Path(directory) / "degree.cbf"
        for case in records["cases"]:
            n, cap, s = case["points"], case["cap"], case["exceptions"]
            grouped_mode = "indices" in case
            if n not in remaining:
                raise ValueError("Unexpected ground size")
            if (cap,s) == (67,1):
                if grouped_mode or n in sparse:
                    raise ValueError("Unexpected initial-cap case")
                sparse.add(n)
            elif (cap,s) == (73,allowed):
                if grouped_mode:
                    indices = case["indices"]
                    if not indices or indices != sorted(set(indices)) or not set(indices) <= remaining[n]:
                        raise ValueError("Overlapping or extraneous star group")
                    remaining[n].difference_update(indices)
                elif remaining[n]:
                    remaining[n].clear()
                else:
                    raise ValueError("Redundant all-order exclusion")
            else:
                raise ValueError("Unexpected degree assumption")
            closed, digest = receipts(case["solvers"])
            if not closed:
                raise ValueError("Missing strict infeasibility verdict")
            if rebuild:
                if grouped_mode:
                    actual = grouped(path,n,cap,s,case["indices"],use_pair=case.get("use_pair",False))
                else:
                    actual = export(path,n,cap,s)
                if actual != case["build"] or sha256(path.read_bytes()).hexdigest() != digest:
                    raise ValueError(f"Input mismatch at {(n,cap,s)}")
    if sparse != set(range(17,21)) or any(remaining.values()):
        raise ValueError("Incomplete ground or star coverage")
    print(f"At 149 members every 17–20-point candidate with at most {allowed} degree-74 columns is excluded.")
    print(f"Also checked the four independent 67-degree runner-up inputs. Total models: {len(records['cases'])}.")
    if rebuild:
        print("All archived CBF digests and model dimensions reproduced.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true")
    verify(parser.parse_args().rebuild)
