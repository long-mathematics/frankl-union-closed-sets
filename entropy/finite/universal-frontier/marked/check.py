"""Check the coverage and verdicts in the saved single-thread LP runs."""
import gzip
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def partitions(n, cap):
    if n == 0:
        yield ()
    for first in range(min(cap, n), 0, -1):
        for tail in partitions(n-first, first):
            yield (first, *tail)


def main():
    with gzip.open(HERE / "runs.json.gz", "rt") as stream:
        groups = json.load(stream)
    for key, rows in groups.items():
        n, m, j = map(int, key.split("-"))
        orders = list(partitions(n, n-3))
        if len(orders) != len(rows):
            raise ValueError(f"Incomplete partition coverage at {key}")
        feasible = []
        for i, (order, row) in enumerate(zip(orders, rows)):
            if ((row["n"], row["members"], row["triples"], row["index"]) != (n, m, j, i)
                    or tuple(row["parts"]) != order):
                raise ValueError(f"Incorrect case at {key} index {i}")
            stages = [row["fixed_marks"]]
            if "marked_profiles" in row:
                stages.append(row["marked_profiles"])
            if "closure_and_degrees" in row:
                stages.append(row["closure_and_degrees"])
            if any(status != 2 for status in stages[:-1]) or stages[-1] not in (2, 3):
                raise ValueError(f"Unresolved LP status at {key} index {i}")
            if stages[-1] == 2:
                feasible.append(i)
        expected = [162, 169, 170] if key == "15-151-0" else []
        if expected != feasible:
            raise ValueError(f"Unexpected surviving orders at {key}: {feasible}")
        print(f"{key}: {len(rows)-len(feasible)} of {len(rows)} orders excluded by Gurobi; "
              f"surviving indices {feasible}")
    if set(groups) != {"15-151-0"} | {f"{n}-137-{j}" for n in (17,18) for j in (0,1)}:
        raise ValueError("Incomplete set of member, dimension and triple-count cases")


if __name__ == "__main__":
    main()
