"""Check coverage and classify the stored conic outcomes on 17 points at zero triples."""
from collections import Counter
import gzip
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    from tree_replay import partitions
    orders = list(partitions(17, 14))
    with gzip.open(HERE.parent / "size139/runs.json.gz", "rt") as stream:
        required = set(json.load(stream)["17-139-0"]["survivors"])
    counts = Counter()
    for row in json.loads((HERE / "mixed-17-139-0.json").read_text()):
        index = row["index"]
        required.remove(index)
        build = row["build"]
        if (build["points"], build["members"], build["triples"], tuple(build["parts"])) != (17, 139, 0, orders[index]):
            raise ValueError("incorrect marked conic case")
        mosek, copt = row["solvers"]
        if {mosek["solver"], copt["solver"]} != {"mosek", "copt"} or mosek["sha256"] != copt["sha256"]:
            raise ValueError("solvers did not read the same CBF")
        if (mosek["status"], mosek["problem_status"]) != ("solsta.prim_infeas_cer", "prosta.prim_infeas"):
            raise ValueError("missing MOSEK infeasibility verdict")
        counts[copt["status"]] += 1
    if required:
        raise ValueError("missing star partitions")
    print(f"MOSEK excluded all {sum(counts.values())} residual orders. COPT outcomes: {dict(counts)}.")


if __name__ == "__main__":
    main()
