"""Export or independently re-solve the n=17, m=137, J=0, index=290 leaf."""
import argparse
from pathlib import Path
import sys
from unittest.mock import patch


def export(path):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import gurobipy as gp
    from profiles import solve

    optimize = gp.Model.optimize
    stages = []

    def export_infeasible(model):
        model.Params.InfUnbdInfo = 1
        optimize(model)
        stage = (model.Status, model.NumVars, model.NumConstrs)
        stages.append(stage)
        print("Gurobi status, variables, rows", *stage)
        if model.Status == gp.GRB.INFEASIBLE:
            model.write(str(path))

    with patch.object(gp.Model, "optimize", export_infeasible):
        solve(17, 137, 0, [290], 30, sys.stdout)
    assert [s for s, _, _ in stages] == [2, 2, 3]


def replay(path):
    import cplex

    with cplex.Cplex(str(path)) as lp:
        lp.set_log_stream(None)
        lp.set_results_stream(None)
        lp.parameters.threads.set(1)
        lp.parameters.timelimit.set(60)
        lp.parameters.lpmethod.set(2)
        lp.solve()
        print("CPLEX", lp.get_version(), lp.variables.get_num(),
              lp.linear_constraints.get_num(), lp.solution.get_status_string())
        assert lp.solution.get_status() == lp.solution.status.infeasible


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["export", "replay"])
    parser.add_argument("mps", type=Path)
    args = parser.parse_args()
    (export if args.action == "export" else replay)(args.mps)
