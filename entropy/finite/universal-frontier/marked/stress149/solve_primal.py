"""Re-solve the fixed four-set model in primal form with MOSEK presolve disabled."""
import argparse
import hashlib
import json
from pathlib import Path
import mosek


def solve(path):
    with mosek.Task() as task:
        task.readdata(str(path))
        task.putintparam(mosek.iparam.num_threads, 1)
        task.putintparam(mosek.iparam.solve_form, mosek.solveform.primal)
        task.putintparam(mosek.iparam.presolve_use, mosek.presolvemode.off)
        task.putdouparam(mosek.dparam.optimizer_max_time, 8)
        termination = task.optimize()
        solution = mosek.soltype.itr
        names = ("primal_objective", "primal_constraint_violation", "primal_variable_violation",
                 "primal_psd_variable_violation", "primal_cone_violation", "primal_integrality_violation",
                 "dual_objective", "dual_constraint_violation", "dual_variable_violation",
                 "dual_psd_variable_violation", "dual_cone_violation")
        info = dict(zip(names, task.getsolutioninfo(solution), strict=True))
        return {"sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "solver": "mosek",
                "version": ".".join(map(str, mosek.Env.getversion())), "threads": 1,
                "seconds_limit": 8, "solve_form": "primal", "presolve": "off",
                "status": str(task.getsolsta(solution)), "problem_status": str(task.getprosta(solution)),
                "termination": str(termination), "solution_info": info}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    output = json.dumps(solve(args.input), indent=2)
    if args.out:
        args.out.write_text(output + "\n")
    print(output)
