"""Replay all five 15-point, 153-member one-triple cases."""

from pathlib import Path
import gzip
import json
import sys

HERE = Path(__file__).resolve().parent
STARS = HERE.parents[2] / "universal-frontier/sixteen151/structure/disjoint-stars"
sys.path.insert(0, str(STARS))
from higher import old, verify


def check():
    with gzip.open(HERE / "certificates.json.gz", "rt") as stream:
        cases = json.load(stream)
    expected = set(range(8, 13))
    assert len(cases) == len(expected)
    for case in cases:
        n, m, r = case["points"], case["members"], case["base"]
        assert (n, m) == (15, 153) and r in expected
        expected.remove(r)
        old.check_cube(n, r)
        verify(n, m, r, case["integer_multipliers"])
    assert not expected
    print(
        "15 points and 153 members with one triple: all five disjoint-base ranks verified exactly."
    )


if __name__ == "__main__":
    check()
