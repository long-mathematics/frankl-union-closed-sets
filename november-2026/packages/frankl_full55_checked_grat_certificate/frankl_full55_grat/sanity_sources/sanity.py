#!/usr/bin/env python3
"""Positive and negative finite checks of the exact block encoding."""
import json
from pathlib import Path
from pysat.solvers import Cadical195
from block_sat import build, decode
from verify_blocks import verify


def check(name, expected, **kwargs):
    cnf, parameters, names = build(**kwargs)
    with Cadical195(bootstrap_with=cnf.clauses) as solver:
        answer = solver.solve()
        assert answer == expected, (name, answer, expected)
        item = {"name": name, "status": "sat" if answer else "unsat",
                "variables": parameters["variables"], "clauses": parameters["clauses"]}
        if answer:
            result = decode(solver.get_model(), parameters, names)
            result["status"] = "sat"
            item["replay"] = verify(result)
            if name == "Boolean_4_coordinates":
                assert item["replay"]["original_family"] == list(range(16))
                assert item["replay"]["original_frequencies"] == [8] * 4
    return item


if __name__ == "__main__":
    results = [
        check("Boolean_4_coordinates", True, w=2, side=4, cap=8,
              min_size=1, extra_critical=1),
        check("Boolean_pair_cap7", False, w=2, side=4, cap=7,
              min_size=1, extra_critical=0),
        check("fixed_closed_10_row_family", True, w=2, side=2, cap=6,
              min_size=1, extra_critical=0,
              fixed_blocks={"L": [0, 1, 2, 3], "R": [0, 3],
                            "S": [0, 3], "T": [0, 3]}),
        check("missing_R_intersection", False, w=2, side=2, cap=10,
              min_size=1, extra_critical=0,
              fixed_blocks={"L": [0, 1, 2, 3], "R": [1, 2],
                            "S": [0, 3], "T": [0, 3]}),
    ]
    output = {"all_checks_passed": True, "checks": results}
    Path(__file__).with_name("sanity_results.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))
