"""Replay the pure-star screening comparison and the separate 143-member certificates."""

from importlib.util import module_from_spec, spec_from_file_location
import gzip
import json
import sys

from screen import EXPECTED, HERE, inventory

CUBE = HERE.parents[1] / "one-triple/disjoint-cube"
sys.path.insert(0, str(CUBE))
spec = spec_from_file_location("disjoint_cube_replay", CUBE / "check.py")
cube = module_from_spec(spec)
spec.loader.exec_module(cube)


def main():
    with gzip.open(HERE / "certificates.json.gz", "rt") as stream:
        cases = json.load(stream)
    expected = {(n, 143, r) for n in EXPECTED for r in range(8, n - 2)}
    assert len(cases) == len(expected) == 34
    for case in cases:
        key = (case["points"], case["members"], case["base"])
        assert key in expected
        expected.remove(key)
        cube.check_cube(key[0], key[2])
        cube.exact(case)
    assert not expected
    for n, totals in EXPECTED.items():
        found = inventory(n)
        assert (
            tuple(
                found[stage, stat]
                for stage in ("eligible", "packing", "both")
                for stat in ("orders", "placements")
            )
            == totals
        )
    print("34 exact cube-rank certificates and four pure-star inventories verified.")


if __name__ == "__main__":
    main()
