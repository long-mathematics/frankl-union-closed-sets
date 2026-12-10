"""Solve each retained avoidance leaf from its inequalities, without using a dual ray."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import zipfile

from shorten import ARCHIVE, System, walk


def expression(terms):
    parts = [f"{a:+d} x{i}" for i, a in terms]
    return "\n  ".join(" ".join(parts[i:i+12]) for i in range(0, len(parts), 12)) or "0 x0"


def lp_solver(name):
    if name == "cplex":
        import cplex

        def solve(path):
            with cplex.Cplex() as model:
                model.set_results_stream(None)
                model.set_log_stream(None)
                model.set_warning_stream(None)
                model.read(str(path))
                model.parameters.threads.set(1)
                model.parameters.preprocessing.reduce.set(0)
                model.solve()
                return model.solution.get_status() == model.solution.status.infeasible
    elif name == "copt":
        import coptpy as cp
        env = cp.Envr()

        def solve(path):
            model = env.createModel()
            model.setParam("Logging", 0)
            model.setParam("Threads", 1)
            model.read(str(path))
            model.solve()
            return model.Status == cp.COPT.INFEASIBLE
    else:
        import gurobipy as gp
        env = gp.Env(empty=True)
        env.setParam("OutputFlag", 0)
        env.start()

        def solve(path):
            with gp.read(str(path), env=env) as model:
                model.Params.Threads = 1
                model.Params.DualReductions = 0
                model.optimize()
                return model.Status == gp.GRB.INFEASIBLE
    return solve


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("solver", choices=["gurobi", "cplex", "copt"])
    args = parser.parse_args()
    if sha256(args.archive.read_bytes()).hexdigest() != ARCHIVE:
        raise ValueError("wrong avoidance archive")
    certificates = json.loads(Path(__file__).with_name("shortcuts.json").read_text())
    solve = lp_solver(args.solver)
    total = 0
    with zipfile.ZipFile(args.archive) as z, TemporaryDirectory() as tmp:
        path = Path(tmp) / "leaf.lp"
        names = sorted(k for k in z.namelist() if k.startswith("linear/") and k.endswith(".json"))
        if len(names) != 38 or set(names) != set(certificates):
            raise ValueError("incorrect system inventory")
        for name in names:
            data = json.loads(z.read(name))
            system = System(data)
            rows = {k: f" {expression(terms)} <= {rhs}" for k, (terms, rhs, _) in system.rows.items()}

            def check_leaf(system, allowed, lower, upper):
                lines = ["Minimize", " 0 x0", "Subject To"]
                lines.extend(rows[k] for k in sorted(allowed))
                lines.append("Bounds")
                for i, (lo, hi) in enumerate(zip(lower, upper, strict=True)):
                    lines.append(f" {lo} <= x{i}" + ("" if hi is None else f" <= {hi}"))
                lines.append("End")
                path.write_text("\n".join(lines)+"\n")
                if not solve(path):
                    raise ValueError(f"{args.solver} did not certify LP infeasibility in {name}")

            count = walk(system, data["tree"], certificates[name], leaf_check=check_leaf)
            total += count["linear"]
            print(name, count["linear"], flush=True)
    print(f"{args.solver} reported all {total} retained LP leaves infeasible.")


if __name__ == "__main__":
    main()
