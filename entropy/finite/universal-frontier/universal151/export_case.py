"""Write one of the 103 new primary conic inputs and verify it against its receipt."""
import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("section", choices=("outer", "inner", "weighted"))
    parser.add_argument("index", type=int, help="zero-based index into the section's archive")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if not __debug__:
        parser.error("Enable Python assertions")
    folder = HERE / args.section
    with gzip.open(folder / "runs.json.gz", "rt") as stream:
        rows = json.load(stream)
    if not 0 <= args.index < len(rows):
        parser.error(f"Expected an index from 0 through {len(rows)-1}")
    sys.path.insert(0, str(folder))
    row = rows[args.index]
    if args.section == "weighted":
        from model import export
        metadata = export(args.output, row["n"])
    elif args.section == "inner":
        from model import build_case
        metadata = build_case(args.output, row)
    else:
        from check import build
        metadata = build(args.output, row)
    digest = sha256(args.output.read_bytes()).hexdigest()
    if metadata != row["build"] or any(s["sha256"] != digest for s in row["solvers"]):
        raise ValueError("Generated input differs from its archived dimensions or digest")
    print(f"{args.output}  {digest}")


if __name__ == "__main__":
    main()
