"""Translate the archived solver verdicts to the four integer columns read by concrete.rs."""
import gzip
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def status(rec):
    def infeasible(r):
        return ((r["solver"] == "copt" and r["status"] == "infeasible") or
                (r["solver"] == "mosek" and r["status"] == "solsta.prim_infeas_cer"
                 and r["problem_status"] == "prosta.prim_infeas"))
    return int(any(infeasible(r) for r in rec["solves"]))


def write_inputs(directory):
    with gzip.open(directory / "runs.json.gz", "rt") as stream:
        for row in json.load(stream):
            a, *rest = row["anchors"]
            print(row["count"], a, rest[0] if rest else 0, status(row))
    for row in json.loads((directory.parent / "anchor-runs.json").read_text())["cases"]:
        if not row["absent"]:
            print(24, row["anchor"], 0, status(row))


if __name__ == "__main__":
    write_inputs(HERE)
