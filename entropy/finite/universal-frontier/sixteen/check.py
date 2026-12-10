"""Check complete coverage of the 16-point, 139-member size exclusion."""
import gzip
import json
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
FRONTIER = HERE.parent


def load(path, name):
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    hierarchy = load(FRONTIER / "marked/tree_replay.py", "inventory")
    rank = load(FRONTIER.parent / "rank-extension/check.py", "size_ranks")
    with gzip.open(FRONTIER / "rank-certificates.json.gz", "rt") as stream:
        prices = json.load(stream)
    for j in (4, 5):
        rank.verify(16, 139, j, (), prices[f"16-139-{j}"])

    with gzip.open(FRONTIER / "marked/tree-runs.json.gz", "rt") as stream:
        records = [r for r in json.load(stream) if (r["n"], r["members"]) == (16, 139)
                   and not r["flat"] and not r["star_degrees"]]
    if sorted(r["triples"] for r in records) != [0, 1, 2, 3]:
        raise ValueError("missing or repeated triple counts")
    required = set()
    for record in records:
        hierarchy.check(record)
        required.update((record["triples"], index) for index in record["survivors"])
    parts = list(hierarchy.partitions(16, 13))
    antichain = (0, parts.index((1,)*16))
    unresolved = set()
    for row in json.loads((HERE / "orders.json").read_text()):
        case = row["triples"], row["index"]
        if row["n"] != 16 or row["members"] != 139 or tuple(row["parts"]) != parts[case[1]]:
            raise ValueError("wrong marked-order input")
        required.remove(case)
        for stage in ("fixed_marks", "marked_profiles", "closure_and_degrees"):
            if row[stage] == 3:
                break
            if row[stage] != 2:
                raise ValueError("unresolved LP solver status")
        else:
            unresolved.add(case)
    if required or unresolved != {antichain}:
        raise ValueError("unexpected uncovered branches")
    subprocess.run([sys.executable, "-B", FRONTIER / "critical-point/check.py"], check=True)
    print("Covered 16 points and 139 members at all six possible triple counts.")


if __name__ == "__main__":
    main()
