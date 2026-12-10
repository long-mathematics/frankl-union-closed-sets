"""Cross-check the paired CBF records against the 18-point orbit-LP survivors."""
import gzip
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(path):
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        return json.load(stream)


def main():
    orbit = read(HERE.parents[1] / "size139/runs.json.gz")["18-139-0"]
    expected = {r["index"]: r["parts"] for r in orbit["orbits"]
                if r["index"] in orbit["survivors"]}
    records = read(HERE / "runs.json.gz")
    agreed = 0
    for run in records["paired"]:
        index = run["index"]
        if expected.pop(index) != run["parts"]:
            raise ValueError("wrong star partition")
        build = run["build"]
        if (build["points"], build["members"], build["triples"], build["parts"]) != (18, 139, 0, run["parts"]):
            raise ValueError("incorrect scope")
        mosek, copt = run["solves"]
        if (mosek["solver"], copt["solver"]) != ("mosek", "copt") or mosek["sha256"] != copt["sha256"]:
            raise ValueError("inconsistent paired input")
        rejected = (mosek["status"] == "solsta.prim_infeas_cer", copt["status"] == "infeasible")
        if not any(rejected):
            raise ValueError("no exclusion for this partition")
        agreed += all(rejected)
    if expected or len(records["paired"]) != 20 or agreed != 13:
        raise ValueError("incorrect coverage or agreement count")
    print("All 20 orbit survivors have paired-input numerical exclusions; 13 are reported by both solvers.")


if __name__ == "__main__":
    main()
