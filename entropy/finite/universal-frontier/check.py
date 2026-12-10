"""Replay the integer rank certificates for the seven odd sizes below 151."""
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
import csv
import gzip
import json

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("fixed_rank", HERE.parent / "rank-extension/check.py")
rank = module_from_spec(spec)
spec.loader.exec_module(rank)


def main():
    with gzip.open(HERE / "rank-certificates.json.gz", "rt") as stream:
        proofs = json.load(stream)
    with (HERE / "rank-screen.tsv").open() as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    expected = {(n, m, j) for m in range(137, 151, 2) for n in (16, 17, 18)
                for j in range(n // 3 + 1) if (n,m) != (16,137)}
    covered = set()
    accepted = 0
    for row in rows:
        key = tuple(int(row[k]) for k in ("points","members","triples"))
        if key in covered:
            raise ValueError(f"duplicate case {key}")
        covered.add(key)
        name = "-".join(map(str, key))
        if row["initial_rank_lp"] == "infeasible":
            rank.verify(*key, (), proofs[name])
            accepted += 1
        elif row["initial_rank_lp"] != "feasible" or name in proofs:
            raise ValueError(f"inconsistent screen entry at {key}")
    if expected != covered or accepted != len(proofs):
        raise ValueError("incomplete coverage or extra certificate")
    print(f"{accepted} exact infeasibility checks across {len(covered)} initial rank LPs.")


if __name__ == "__main__":
    main()
