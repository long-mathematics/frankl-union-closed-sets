"""Check exhaustive count coverage, input-hash agreement, and recorded solver statuses."""
from collections import Counter
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    runs = json.loads((HERE / "runs.json").read_text())
    covered = Counter()
    outcomes = {}
    for row in runs:
        lo, hi = row["four_sets"]
        covered.update(range(lo, hi+1))
        solves = row["solves"]
        assert len({s["sha256"] for s in solves}) == 1
        assert all(len(s["sha256"]) == 64 and s["threads"] == 1 for s in solves)
        engines = {s["solver"] for s in solves}
        assert engines == {"mosek", "copt"}
        positive = {s["solver"] for s in solves if s["status"] in ("solsta.optimal", "optimal")}
        excluded = any((s["status"] == "solsta.prim_infeas_cer" and
                        s["problem_status"] == "prosta.prim_infeas") or
                       s["status"] == "infeasible" for s in solves)
        assert not (excluded and positive)
        outcomes[lo, hi] = "infeasible" if excluded else "feasible" if positive == engines else "unresolved"
        if lo == hi == 24:
            replay = next(s for s in solves if s.get("solve_form") == "primal")
            assert replay["termination"] == "rescode.ok" and replay["presolve"] == "off"
            assert replay["problem_status"] == "prosta.prim_and_dual_feas"
            assert max(abs(value) for key, value in replay["solution_info"].items()
                       if "violation" in key) < 1e-8
    assert covered == Counter(range(132))
    assert {b for b, v in outcomes.items() if v == "infeasible"} == {(0, 19), (20, 20), (26, 131)}
    assert {b for b, v in outcomes.items() if v == "feasible"} == {(24, 24)}
    for bounds, outcome in outcomes.items():
        print(*bounds, outcome)


if __name__ == "__main__":
    main()
