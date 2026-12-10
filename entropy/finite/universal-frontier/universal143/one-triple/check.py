"""Replay every maximal disjoint-member rank of a unique triple at size 141."""
from collections import Counter
import gzip
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
CUBE = HERE.parents[1] / "sixteen151/one-triple/disjoint-cube"
sys.path.insert(0, str(CUBE))
spec = spec_from_file_location("disjoint_cube_checks", CUBE / "check.py")
cube = module_from_spec(spec)
spec.loader.exec_module(cube)


def main():
    with gzip.open(HERE / "certificates.json.gz", "rt") as stream:
        cases = json.load(stream)
    expected = {(n, 141, r) for n in (18, 19, 20) for r in range(8, n - 2)}
    assert len(cases) == len(expected) == 27
    verified = Counter()
    for case in cases:
        key = (case["points"], case["members"], case["base"])
        assert key in expected
        expected.remove(key)
        cube.check_cube(key[0], key[2])
        cube.exact(case)
        verified[key[0]] += 1
    assert not expected
    for n, count in sorted(verified.items()):
        print(f"{n} points and 141 members with one triple: {count} maximal-base ranks verified exactly.")


if __name__ == "__main__":
    main()
