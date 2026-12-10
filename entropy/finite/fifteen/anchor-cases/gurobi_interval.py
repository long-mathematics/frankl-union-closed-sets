"""Test a variable-size fifteen-point interval with integer rank counts in Gurobi."""

import argparse
from fractions import Fraction
import json
from math import comb
from pathlib import Path
import sys

import gurobipy as gp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check import valid_fibre

RANK = HERE.parents[1] / "rank-entropy"
sys.path.insert(0, str(RANK))
import interval as iv


def directions(lo, hi):
    entropies, grams = [], []
    for file in sorted((RANK / "intervals/compressed").glob("*.json")):
        start, end, en, gr, *_ = json.loads(file.read_text())
        if lo <= end and start <= hi:
            for target, source in [(entropies, en), (grams, gr)]:
                for row in source:
                    if row not in target:
                        target.append(row)
    return entropies, grams


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("minimum", choices=(4, 5), type=int)
    parser.add_argument("residual_low", type=int, help="lower bound on L = m - 17")
    parser.add_argument("residual_high", type=int, help="upper bound on L = m - 17")
    parser.add_argument("--seconds", type=int, default=100)
    parser.add_argument("--threads", type=int, default=1)
    args = parser.parse_args()
    k, lo, hi = args.minimum, args.residual_low, args.residual_high
    if not 1 <= lo < hi <= 32751:
        parser.error("The positive residual interval must lie within the fifteen-point cube.")
    en, gr = directions(lo, hi)
    rows = iv.make(lo, hi, en, gr, compressed=True)
    model = gp.Model()
    model.Params.OutputFlag = 0
    model.Params.Threads = args.threads
    model.Params.NonConvex = 2
    model.Params.TimeLimit = args.seconds
    model.Params.NumericFocus = 1
    variables = {}

    def var(key):
        if key not in variables:
            if key == "y":
                variables[key] = model.addVar(lb=0, ub=0)
            elif key[0] == "P":
                variables[key] = model.addVar(vtype=gp.GRB.INTEGER, ub=min(hi, comb(15, key[1])))
            elif key[0] == "Q":
                variables[key] = model.addVar(vtype=gp.GRB.INTEGER, ub=16)
            else:
                variables[key] = model.addVar(ub=hi)
        return variables[key]

    for row, rhs in rows:
        scale = max([1, *(abs(c) for c in row.values())])
        model.addConstr(gp.quicksum(float(Fraction(c) / scale) * var(key) for key, c in row.items())
                        <= float(Fraction(rhs) / scale))

    def count(b):
        return var(iv.P(b)) + var(iv.Q(b))

    model.addConstr(gp.quicksum(count(b) for b in range(3, k)) == 0)
    model.addConstr(gp.quicksum(count(b) for b in range(3, 6)) >= 30)
    model.addConstr(gp.quicksum(count(b) for b in range(3, 7)) >= 55)
    model.addConstr(count(k) <= (138 if k == 4 else 991))
    model.addConstr(count(k) >= (1 if k == 4 else 53))
    model.addConstr(gp.quicksum(var(iv.Y(a, a + 1, a + 1)) for a in range(3, 13))
                    >= 30 * var(iv.S(15)))

    half = model.addVar(vtype=gp.GRB.INTEGER, lb=(lo + 1) // 2, ub=hi // 2)
    model.addConstr(gp.quicksum(var(iv.P(a)) for a in iv.A) == 2 * half)
    model.addQConstr(var(iv.S(15)) * half == 0.5)
    for a in range(3, 16):
        model.addQConstr(var(iv.S(a)) == var(iv.S(15)) * var(iv.Q(a)))
    for a in iv.A:
        model.addQConstr(var(iv.f(a)) == var(iv.S(15)) * var(iv.P(a)))
        for b in range(a, 14):
            pairs = gp.quicksum(var(iv.Y(a, b, u)) for u in iv.rank(a, b))
            model.addQConstr(pairs == var(iv.f(a)) * var(iv.P(b)))
        for b in range(3, 16):
            pairs = gp.quicksum(var(iv.W(a, b, u)) for u in iv.rank(a, b))
            model.addQConstr(pairs == var(iv.f(a)) * var(iv.Q(b)))

    normals = json.loads((HERE / "trace-normals.json").read_text())
    for a in range(k, 6):
        for e in range(1, 16 - a):
            low = max(0, k - e)
            for vec in normals[f"{a}-{low}"]:
                valid_fibre(a, low, tuple(vec))
                terms = []
                for j, w in zip(range(low, a + 1), [*vec[:-1], -vec[-1]]):
                    b = e + j
                    if b in iv.A:
                        terms.append(w * var(iv.Y(a, b, a + e)))
                    terms.append(w * var(iv.W(a, b, a + e)))
                model.addConstr(gp.quicksum(terms) <= 0)
    model.Params.OutputFlag = 1
    model.optimize()
    print(f"minimum={k} residual={lo}..{hi} status={model.Status} "
          f"nodes={int(model.NodeCount)} solutions={model.SolCount} seconds={model.Runtime:.2f}")
    if model.SolCount:
        print(f"Candidate normalized size in the relaxation: {round(2 * half.X + 17)}")


if __name__ == "__main__":
    main()
