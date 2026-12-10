"""Read an existing CBF unchanged with MOSEK or COPT and report its numerical verdict."""
import argparse
import hashlib
import json
import os
from pathlib import Path
from time import monotonic


def solve(path, name, seconds):
    result = {"input": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
              "solver": name, "threads": 1, "seconds_limit": seconds}
    if name == "mosek":
        import mosek

        with mosek.Task() as task:
            task.readdata(str(path))
            task.putintparam(mosek.iparam.num_threads, 1)
            task.putdouparam(mosek.dparam.optimizer_max_time, seconds)
            start = monotonic()
            trm = task.optimize()
            elapsed = monotonic() - start
            sol = mosek.soltype.itr
            status = task.getsolsta(sol)
            result.update(version=".".join(map(str, mosek.Env.getversion())),
                          status=str(status), problem_status=str(task.getprosta(sol)),
                          termination=str(trm))
            if status == mosek.solsta.optimal:
                result.update(objective=task.getprimalobj(sol), dual_objective=task.getdualobj(sol))
    else:
        import coptpy as cp

        with cp.Envr() as env:
            model = env.createModel("frankl151")
            model.setParam("Logging", 0)
            model.readCbf(str(path))
            model.setParam("Threads", 1)
            model.setParam("TimeLimit", seconds)
            start = monotonic()
            model.solve()
            elapsed = monotonic() - start
            values = {cp.COPT.OPTIMAL: "optimal", cp.COPT.INFEASIBLE: "infeasible",
                      cp.COPT.UNBOUNDED: "unbounded", cp.COPT.TIMEOUT: "timeout",
                      cp.COPT.INF_OR_UNB: "infeasible or unbounded",
                      cp.COPT.NUMERICAL: "numerical", cp.COPT.IMPRECISE: "imprecise"}
            version = ".".join(str(getattr(cp.COPT, "VERSION_" + part))
                               for part in ("MAJOR", "MINOR", "TECHNICAL"))
            result.update(version=version, status=values.get(model.status, str(model.status)))
            if model.status == cp.COPT.OPTIMAL:
                result["objective"] = model.objval
    result["elapsed_seconds"] = round(elapsed, 3)
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("solver", choices=("copt", "mosek"))
    ap.add_argument("input", type=Path)
    ap.add_argument("--seconds", type=int, default=60)
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()
    record = solve(args.input, args.solver, args.seconds)
    if hasattr(os, "sched_getaffinity"):
        record["cpu_affinity"] = sorted(os.sched_getaffinity(0))
    text = json.dumps(record, indent=2)
    if args.out:
        args.out.write_text(text + "\n")
    print(text)
