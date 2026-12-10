"""Run one solver against one unchanged MPS file, on a single logical CPU."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import time


def run(which, path, limit):
    if which == "gurobi":
        import gurobipy as gp

        with gp.Env(empty=True) as env:
            env.setParam("OutputFlag", 0)
            env.setParam("Threads", 1)
            env.start()
            with gp.read(str(path), env=env) as m:
                m.Params.Threads = 1
                m.Params.TimeLimit = limit
                start = time.monotonic()
                m.optimize()
                elapsed = time.monotonic() - start
                labels = {
                    gp.GRB.OPTIMAL: "optimal",
                    gp.GRB.INFEASIBLE: "infeasible",
                    gp.GRB.TIME_LIMIT: "time limit",
                    gp.GRB.INF_OR_UNBD: "infeasible or unbounded",
                }
                return (
                    ".".join(map(str, gp.gurobi.version())),
                    m.NumVars,
                    m.NumConstrs,
                    m.NumIntVars,
                    labels.get(m.Status, str(m.Status)),
                    elapsed,
                )
    if which == "cplex":
        import cplex

        with cplex.Cplex() as m:
            for fn in (m.set_log_stream, m.set_warning_stream, m.set_results_stream):
                fn(None)
            m.parameters.threads.set(1)
            m.parameters.timelimit.set(limit)
            m.parameters.clocktype.set(2)  # elapsed time
            m.read(str(path))
            start = time.monotonic()
            m.solve()
            elapsed = time.monotonic() - start
            status = m.solution.get_status_string()
            return (
                m.get_version(),
                m.variables.get_num(),
                m.linear_constraints.get_num(),
                m.variables.get_num_integer() + m.variables.get_num_binary(),
                status,
                elapsed,
            )
    import coptpy as cp

    with cp.Envr() as env:
        m = env.createModel()
        m.setParam("Logging", 0)
        m.setParam("Threads", 1)
        m.setParam("BarThreads", 1)
        m.setParam("SimplexThreads", 1)
        m.setParam("CrossoverThreads", 1)
        m.setParam("TimeLimit", limit)
        m.read(str(path))
        start = time.monotonic()
        m.solve()
        elapsed = time.monotonic() - start
        labels = {
            cp.COPT.OPTIMAL: "optimal",
            cp.COPT.INFEASIBLE: "infeasible",
            cp.COPT.TIMEOUT: "time limit",
            cp.COPT.INF_OR_UNB: "infeasible or unbounded",
        }
        ver = ".".join(
            str(getattr(cp.COPT, k))
            for k in ("VERSION_MAJOR", "VERSION_MINOR", "VERSION_TECHNICAL")
        )
        return (
            ver,
            m.Cols,
            m.Rows,
            m.Ints + m.Bins,
            labels.get(m.Status, str(m.Status)),
            elapsed,
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("solver", choices=("gurobi", "cplex", "copt"))
    p.add_argument("model", type=Path)
    p.add_argument("--seconds", type=float, default=60)
    args = p.parse_args()
    if args.seconds <= 0:
        p.error("please supply a positive time limit")
    cpu = min(os.sched_getaffinity(0))
    os.sched_setaffinity(0, {cpu})
    for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[key] = "1"
    digest = hashlib.sha256(args.model.read_bytes()).hexdigest()
    ver, cols, rows, ints, verdict, elapsed = run(args.solver, args.model, args.seconds)
    print(
        json.dumps(
            dict(
                solver=args.solver,
                version=ver,
                model=args.model.name,
                sha256=digest,
                columns=cols,
                rows=rows,
                integer_variables=ints,
                threads=1,
                cpu=cpu,
                limit=args.seconds,
                status=verdict,
                solve_seconds=round(elapsed, 3),
            )
        )
    )
