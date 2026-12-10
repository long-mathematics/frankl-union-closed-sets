"""Verify every multiple-triple branch on 17 points at 141 members."""
import gzip
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("interval_transfer", HERE.parents[1] / "structure/transfer.py")
transfer = module_from_spec(spec)
spec.loader.exec_module(transfer)


def main():
    with gzip.open(HERE / "two-triples.json.gz", "rt") as stream:
        prices = json.load(stream)
    transfer.multiple.audit_trace_rows()
    transfer.multiple.verify(17, 141, 2, prices)
    print(f"Two triples: exact contradiction with {len(prices)} positive integer multipliers.")

    for j in (3, 4):
        prices = transfer.price_archive("size139")[f"17-139-{j}"]["prices"]
        c, rhs, entropy_weight = transfer.collect(17, j, 141, prices)
        rhs += entropy_weight * transfer.fixed.entropy_rhs(17, 122)
        if transfer.margin(17, j, 141, c, rhs) <= 0:
            raise ValueError(f"Nonpositive separation at {j} triples")
        print(f"{j} triples: exact 139-member prices verified directly at 141 members.")

    baseline = transfer.price_archive("rank")["17-141-5"]
    transfer.fixed.verify(17, 141, 5, (), baseline)
    print(f"Five triples: exact contradiction with {len(baseline)} positive integer multipliers.")


if __name__ == "__main__":
    main()
