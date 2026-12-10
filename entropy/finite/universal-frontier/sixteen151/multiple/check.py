"""Replay the 16-point cases at 143, 145 and 147 members with at least two triples."""

import gzip
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
FRONTIER = HERE.parents[1]
spec = spec_from_file_location("multiple_triples", FRONTIER / "sixteen149/multiple/check.py")
multiple = module_from_spec(spec)
spec.loader.exec_module(multiple)


def read_prices(path):
    with gzip.open(path, "rt") as stream:
        return json.load(stream)


def main():
    member_counts = (143, 145, 147)
    new = read_prices(HERE / "certificates.json.gz")
    initial = read_prices(FRONTIER / "rank-certificates.json.gz")
    expected = {f"16-{m}-{j}" for m in member_counts for j in (2, 3, 4)}
    if set(new) != expected:
        raise ValueError("Incomplete or unexpected multiple-triple certificate inventory")

    multiple.audit_trace_rows()
    for members in member_counts:
        for triples in (2, 3, 4, 5):
            name = f"16-{members}-{triples}"
            if triples == 5:
                prices = initial[name]
                multiple.fixed.verify(16, members, triples, (), prices)
            else:
                prices = new[name]
                multiple.verify(16, members, triples, prices)
            print(f"{members} members, {triples} triples: exact contradiction, {len(prices)} prices")


if __name__ == "__main__":
    main()
