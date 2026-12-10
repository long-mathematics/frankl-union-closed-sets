"""Run Gurobi's rank-product relaxation at a fixed odd size on fifteen points."""

import argparse
from collections import Counter
from fractions import Fraction
import gzip
import json
from pathlib import Path
import sys

import gurobipy as gp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check import extension, extra_rows, fibre_row, rank


def rank_directions(k):
    """Use the existing fixed-size Gram and entropy directions from discovery."""
    parent = HERE.parents[1] / "rank-extension"
    with gzip.open(parent / "certificates.json.gz", "rt") as f:
        records = json.load(f)
    lists = [prices for key, prices in records.items() if key.split("-", 1)[0] == "15"]
    if k == 5:
        with gzip.open(parent / "minimum-five.json.gz", "rt") as f:
            lists.extend(json.load(f).values())
    return sorted({tuple(tag) for prices in lists for tag, _ in prices if tag[0] in ("en", "gram")})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("members", type=int)
    parser.add_argument("minimum", type=int, choices=(4, 5))
    parser.add_argument("lower_count", type=int)
    parser.add_argument("upper_count", type=int)
    parser.add_argument("--seconds", type=int, default=120)
    parser.add_argument("--threads", type=int, default=1)
    args = parser.parse_args()
    m, k, lo, hi = args.members, args.minimum, args.lower_count, args.upper_count
    if m % 2 != 1 or m < 147 or not 1 <= lo <= hi:
        parser.error("Use an odd normalized size of at least 147 and a positive count interval.")
    L = m - 17
    rows = extension.model(15, m, 0, (), minimum_five=(k == 5))
    extra_rows(rows, k, lo, hi)
    normals = json.loads((HERE / "trace-normals.json").read_text())
    # Use the checked candidate normals, including rows which may receive zero
    # weight in any of the exact LP leaves distributed alongside this script.
    active_fibres = []
    for a in range(k, 6):
        for e in range(1, 16 - a):
            for vec in normals[f"{a}-{max(0, k-e)}"]:
                active_fibres.append(fibre_row(k, ["fibre", a, e, *vec]))

    with gp.Env(empty=True) as env:
        env.setParam("OutputFlag", 0)
        env.start()
        with gp.Model(env=env) as model:
            model.Params.Threads = args.threads
            model.Params.NonConvex = 2
            model.Params.NumericFocus = 1
            model.Params.InfUnbdInfo = 1
            model.Params.DualReductions = 0
            model.Params.Method = 1
            model.Params.TimeLimit = args.seconds
            variables = {}
            linear = [extension.inequality(15, rows, t, L) for t in [*rows, *rank_directions(k)]]
            for terms, rhs in [*linear, *active_fibres]:
                summed = Counter()
                for key, coefficient in terms:
                    summed[key] += coefficient
                co = {key: coefficient for key, coefficient in summed.items() if coefficient}
                if not co and rhs >= 0:
                    continue
                scale = max((abs(v) for v in co.values()), default=1)
                for key in co:
                    if key not in variables:
                        variables[key] = model.addVar()
                expr = gp.LinExpr([float(Fraction(v, scale)) for v in co.values()],
                                  [variables[key] for key in co])
                model.addConstr(expr <= float(Fraction(rhs, scale)))

            ranks = range(3, 14)
            for a in ranks:
                variables[rank.F(a)].VType = gp.GRB.INTEGER
                variables[rank.F(a)].UB = L
            for b in range(3, 16):
                variables[rank.S(b)].VType = gp.GRB.INTEGER
                variables[rank.S(b)].UB = 16
            for a in ranks:
                for b in range(a, 14):
                    pairs = gp.quicksum(variables[rank.k(a, b, u)]
                                       for u in extension.union_sizes(15, a, b))
                    model.addQConstr(pairs == variables[rank.F(a)] * variables[rank.F(b)])
                for b in range(3, 16):
                    pairs = gp.quicksum(variables[rank.W(a, b, u)]
                                       for u in extension.union_sizes(15, a, b))
                    model.addQConstr(pairs == variables[rank.F(a)] * variables[rank.S(b)])
            model.Params.OutputFlag = 1
            model.optimize()
            print(f"m={m} rank={k} count={lo}..{hi} "
                  f"status={model.Status} solutions={model.SolCount} "
                  f"nodes={int(model.NodeCount)} seconds={model.Runtime:.2f}")


if __name__ == "__main__":
    main()
