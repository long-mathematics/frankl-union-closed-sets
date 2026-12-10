"""Check every triple count on sixteen points at 141 members."""
import argparse
import gzip
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
FRONTIER = HERE.parents[1]


def load(name, file):
    spec = spec_from_file_location(name, file)
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main(rebuild=False):
    groups = load("group_inventory", HERE.parent / "check.py")
    orders = list(groups.partitions(16,13))
    if len(orders) != 227:
        raise ValueError("wrong order enumeration")
    with gzip.open(HERE / "runs.json.gz", "rt") as stream:
        records = json.load(stream)
    if any((r["n"],r["m"]) != (16,141) for r in records):
        raise ValueError("wrong numerical case")
    groups.check_records({j: set(range(227)) for j in range(3)}, orders, records)
    fixed = load("rank_size", FRONTIER.parent / "rank-extension/check.py")
    completion = load("triple_completion", FRONTIER / "size139/check.py")
    orbits = load("triple_orbits", FRONTIER.parent / "fifteen/integer-ranks/orbits.py")
    with gzip.open(HERE / "disjoint.json.gz", "rt") as stream:
        prices = json.load(stream)
    for j in (3,4):
        completion.verify_prices(16, j, prices[str(j)], fixed, orbits, m=141)
    with gzip.open(FRONTIER / "rank-certificates.json.gz", "rt") as stream:
        fixed.verify(16, 141, 5, (), json.load(stream)["16-141-5"])
    if rebuild:
        groups.rebuild_inputs(16, 141, records)
    print("All six possible triple counts at 16 points and 141 members are covered.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="regenerate each CBF using MOSEK Fusion")
    main(parser.parse_args().rebuild)
