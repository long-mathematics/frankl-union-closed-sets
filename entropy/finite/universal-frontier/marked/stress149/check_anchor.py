"""Verify placement coverage, recorded verdicts and the propagation of excluded four-sets."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def signature(mask):
    blocks = [(mask >> offset) & 3 for offset in (0, 2)]
    if 2 in blocks:
        return None
    singletons = (mask >> 4).bit_count()
    if sum(bool(b) for b in blocks) + singletons < 3:
        return None
    return (*sorted(s.bit_count() for s in blocks), singletons)


def main():
    actual = Counter(signature(sum(1 << i for i in bits)) for bits in combinations(range(16), 4))
    actual.pop(None)
    records = json.loads((HERE / "anchor-runs.json").read_text())["cases"]
    excluded = set()
    positive = {}
    confirmed = {}
    for row in records:
        mask = row["anchor"]
        absent = frozenset(row["absent"])
        solves = row["solves"]
        assert signature(mask) in actual and len({r["sha256"] for r in solves}) == 1
        assert all(r["threads"] == 1 for r in solves)
        yes = {r["solver"] for r in solves if r["status"] in ("solsta.optimal", "optimal")}
        no = any((r["status"] == "solsta.prim_infeas_cer" and r["problem_status"] == "prosta.prim_infeas")
                 or r["status"] == "infeasible" for r in solves)
        assert not (no and yes)
        if absent:
            assert mask not in confirmed and absent == frozenset(excluded)
            confirmed[mask] = yes
        else:
            if no:
                excluded.add(mask)
            if yes:
                positive[mask] = yes
    assert actual == {signature(mask): count for mask, count in
                      ((61440, 495), (57348, 440), (49164, 132), (49157, 66), (32781, 24))}
    assert excluded == {57348, 49157, 32781} and set(positive) == set(confirmed) == {61440, 49164}
    assert confirmed == {61440: {"mosek"}, 49164: {"mosek", "copt"}}
    print("Five anchor types tested. Three excluded types fed back into each remaining test.")
    print("Full two-point star and two singletons feasible in both solvers.")
    print("Four singletons feasible in MOSEK.")


if __name__ == "__main__":
    main()
