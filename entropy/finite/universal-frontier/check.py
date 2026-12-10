"""Replay the integer rank certificates at the smaller or larger ground sizes."""
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
import argparse
import csv
import gzip
import json

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("fixed_rank", HERE.parent / "rank-extension/check.py")
rank = module_from_spec(spec)
spec.loader.exec_module(rank)


def main(higher=False):
    directory = HERE / "higher-ranks" if higher else HERE
    prices = "certificates.json.gz" if higher else "rank-certificates.json.gz"
    outcomes = "screen.tsv" if higher else "rank-screen.tsv"
    with gzip.open(directory / prices, "rt") as stream:
        proofs = json.load(stream)
    with (directory / outcomes).open() as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    expected = {(n, m, j) for m in range(137, 151, 2) for n in (16, 17, 18)
                for j in range(n // 3 + 1) if (n,m) != (16,137)}
    if higher:
        upper = {139: 19, 141: 20, 143: 20, 145: 20, 147: 20, 149: 21}
        expected = {(n, m, j) for m, last in upper.items() for n in range(19, last+1)
                    for j in range(n//3+1)}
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
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--higher", action="store_true", help="check the 19–21 point screen")
    main(parser.parse_args().higher)
