"""Replay the 19-point, 139-member exclusions for two or three triples."""

import gzip
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    spec = spec_from_file_location("orbit_verifier", HERE.parents[1] / "size137/check.py")
    verifier = module_from_spec(spec)
    spec.loader.exec_module(verifier)
    with gzip.open(HERE / "certificates.json.gz", "rt") as stream:
        cases = json.load(stream)
    if set(cases) != {"2", "3"}:
        raise ValueError("Expected precisely the two- and three-triple cases")
    for triples in (2, 3):
        terms = cases[str(triples)]
        verifier.check(19, 139, triples, terms)
        print(f"19 points, 139 members, {triples} triples: {len(terms)} positive integer prices")


if __name__ == "__main__":
    main()
