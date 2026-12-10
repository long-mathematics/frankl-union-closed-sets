"""Check the exhaustive coverage and solver statuses of the one-triple conic runs."""
from collections import Counter, defaultdict
import gzip
import json
from math import comb
from pathlib import Path
from anchor_orbits import triple_placements

HERE = Path(__file__).resolve().parent


def read(name):
    with gzip.open(HERE / name, "rt") as stream:
        return json.load(stream)


def verdict(solves):
    assert solves and len({r["solver"] for r in solves}) == len(solves)
    hashes = {r["sha256"] for r in solves}
    assert len(hashes) == 1 and len(next(iter(hashes))) == 64
    assert all(r["cpu_affinity"] == [2] and r["threads"] == 1 for r in solves)
    assert all(r["status"] not in {"optimal", "solsta.optimal"} for r in solves)
    return any((r["solver"] == "mosek" and r["status"] == "solsta.prim_infeas_cer"
                and r["problem_status"] == "prosta.prim_infeas") or
               (r["solver"] == "copt" and r["status"] == "infeasible")
               for r in solves)


def main():
    cells = read("runs.json.gz")
    selected = {(n, row["index"]): row["parts"] for n in (17, 18)
                for row in cells[f"{n}-139-1"]["orbits"]
                if row["index"] in cells[f"{n}-139-1"]["survivors"]}
    untested = set(selected)
    needs_anchor = set()
    for record in read("triple-cones.json.gz"):
        n, i = record["n"], record["shape_index"]
        untested.remove((n, i))
        b = record["build"]
        assert record["m"] == b["members"] == 139 and record["j"] == b["triples"] == 1
        assert b["points"] == n and b["parts"] == selected[n, i]
        assert record["scalar_psd"] == (n == 18)
        assert {r["solver"] for r in record["solves"]} == {"copt", "mosek"}
        if not verdict(record["solves"]):
            needs_anchor.add((n, i))
    assert not untested and needs_anchor == {(18, 369), (18, 375), (18, 376)}

    placements = {}
    for n, i in needs_anchor:
        parts = selected[n, i]
        options = triple_placements(parts)
        assert sum(options.values()) == comb(len(parts), 3)
        placements.update({(i, triple): count for triple, count in options.items()})
    seen = set()
    split = set()
    bins = defaultdict(list)
    for r in read("anchor-runs.json.gz"):
        b = r["build"]
        case = b["index"], b["T"]
        assert case in placements and b["parts"] == selected[18, case[0]]
        excluded = verdict(r["solves"])
        if "q" not in b:
            assert case not in seen and b["ways"] == placements[case]
            seen.add(case)
            if not excluded:
                split.add(case)
        else:
            assert excluded
            bins[case].append(tuple(b["q"]))
    assert seen == set(placements) and set(bins) == split
    for intervals in bins.values():
        counts = Counter(q for a, b in intervals for q in range(a, b+1))
        assert counts == Counter(range(120))
    print(f"{len(selected)} one-triple star orders checked on 17 and 18 points.")
    print(f"{len(needs_anchor)} orders needed {len(seen)} triple placements.")
    print(f"{len(split)} placements needed {sum(map(len, bins.values()))} four-set bins.")
    print("All branches have a numerical infeasibility verdict.")


if __name__ == "__main__":
    main()
