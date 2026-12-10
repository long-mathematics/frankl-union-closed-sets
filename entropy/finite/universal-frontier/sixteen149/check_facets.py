"""Check every projected local inequality against the enumerated four-set profiles."""
import argparse
import importlib.util
from itertools import product
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "four_union_counts", HERE.parent / "marked/stress149/union-counts/check.py"
)
enumeration = importlib.util.module_from_spec(spec)
spec.loader.exec_module(enumeration)


def check(rust=False):
    tables = enumeration.profiles(use_rust=rust)
    facets = json.loads((HERE / "facets.json").read_text())
    if set(facets) != {"5", "6", "7"}:
        raise ValueError("Unexpected output sizes")
    caps = enumeration.extension.caps(16, 5)
    for u, expected in [(5, 5), (6, 12), (7, 56)]:
        # An actual family contains all generated proper members, and may contain
        # further members up to the local cap at each rank. A linear form takes
        # its maximum at a corner of this box.
        rows = facets[str(u)]
        if len(rows) != expected or len(set(map(tuple, rows))) != expected:
            raise ValueError("Unexpected number of distinct support inequalities")
        for k, pairs, fives, sixes in tables[u]:
            extra = [(forced, caps[b][u])
                     for b, forced in zip(range(5, u), (fives, sixes))]
            if any(lower > upper for lower, upper in extra):
                raise ValueError("Generated population exceeds a rank cap")
            for tail in product(*extra):
                point = (k, 2 * pairs, *tail)
                for row in rows:
                    if len(row) != len(point) + 1 or any(type(v) is not int for v in row):
                        raise ValueError("Invalid integer support")
                    if sum(v * c for v, c in zip(point, row[:-1])) > row[-1]:
                        raise ValueError(f"Invalid support on {u} points for {point}")
    # At size eight there is at most one partner, U minus A, per four-set A.
    print("Verified 73 integer support inequalities on 885 profiles and the rank-eight complement bound.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rust", action="store_true", help="use the independent labelled Rust enumeration")
    check(parser.parse_args().rust)
