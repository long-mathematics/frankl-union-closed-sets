"""Solve a fixed-size residual-rank relaxation with Gurobi."""
import argparse
import gzip
import json
from math import ceil
from pathlib import Path

import gurobipy as gp
from gurobipy import GRB
from check import Case, HERE, RANKS, base, rank


def direction_pool():
    with gzip.open(HERE / "certificates.json.gz", "rt") as stream:
        cases = json.load(stream)
    return sorted({tuple(tag) for case in cases for tag in case[2]
                   if tag[0] in {"gram", "en", "int"}})


def replay_discovery(m, triples, rounds, seconds, bases, export=None):
    case = Case(m, triples, bases=bases)
    if triples:
        case.add_orbits()
    with gp.Env(empty=True) as env:
        env.setParam("OutputFlag", 0)
        env.start()
        with gp.Model(env=env) as model:
            model.Params.Threads = 1
            model.Params.Method = 1
            model.Params.DualReductions = 0
            variables = {}
            present = set()

            def add(tag):
                if tag in present:
                    return
                present.add(tag)
                terms, rhs = case.sparse(tag)
                scale = max((abs(c) for _, c in terms), default=1)
                for k, _ in terms:
                    if k not in variables:
                        variables[k] = model.addVar(lb=0)
                expression = gp.LinExpr([c/scale for _, c in terms], [variables[k] for k, _ in terms])
                model.addConstr(expression <= rhs/scale)

            for tag in list(case.rows) + [("32",), ("stars",), ("floor-six",)] + direction_pool():
                add(tag)
            for i in range(rounds):
                bounds = {}
                for a in RANKS:
                    x = variables[rank.F(a)]
                    ends = []
                    for sign in (1, -1):
                        model.setObjective(sign*x, GRB.MINIMIZE)
                        model.optimize()
                        if model.Status == GRB.INFEASIBLE:
                            if export:
                                model.setObjective(0)
                                model.write(str(export))
                            print(f"Infeasible after rank-bound round {i}.")
                            return
                        if model.Status != GRB.OPTIMAL:
                            raise RuntimeError(f"Rank-bound solve returned status {model.Status}.")
                        ends.append(sign*ceil(sign*x.X-1e-5))
                    bounds[a] = tuple(ends)
                    if ends[0] > ends[1]:
                        print(f"No integer value for residual rank {a}.")
                        return
                if bounds == case.bounds:
                    break
                case.bounds = bounds
                for a in RANKS:
                    for flag, value in enumerate(bounds[a]):
                        add(("limit", a, flag, value))
                    for b in range(a, 14):
                        for flag_a, x in enumerate(bounds[a]):
                            for flag_b, y in enumerate(bounds[b]):
                                add(("product", a, b, flag_a, flag_b, x, y))

            # Binary expansion of each residual rank count gives exact products.
            model.setObjective(0)
            for a in RANKS:
                x = variables[rank.F(a)]
                low, high = case.bounds[a]
                x.LB, x.UB = low, high
                x.VType = GRB.INTEGER
                if high == low:
                    for b in range(a, 14):
                        total = gp.quicksum(variables[rank.k(a, b, u)] for u in base.union_sizes(15, a, b))
                        model.addConstr(total == low*variables[rank.F(b)])
                    continue
                bits = [model.addVar(vtype=GRB.BINARY) for _ in range((high-low).bit_length())]
                model.addConstr(x == low + gp.quicksum((1 << j)*bit for j, bit in enumerate(bits)))
                for b in range(a, 14):
                    y = variables[rank.F(b)]
                    lo_b, hi_b = case.bounds[b]
                    products = []
                    for bit in bits:
                        z = model.addVar(lb=0, ub=hi_b)
                        model.addConstr(z <= hi_b*bit)
                        model.addConstr(z >= lo_b*bit)
                        model.addConstr(z <= y-lo_b*(1-bit))
                        model.addConstr(z >= y-hi_b*(1-bit))
                        products.append(z)
                    total = gp.quicksum(variables[rank.k(a, b, u)] for u in base.union_sizes(15, a, b))
                    model.addConstr(total == low*y + gp.quicksum((1 << j)*z for j, z in enumerate(products)))
            for a in range(3, 15):
                variables[rank.S(a)].VType = GRB.INTEGER
            if export:
                model.write(str(export))
                print(f"Wrote fixed-size rank MIP to {export}.")
                return
            model.Params.TimeLimit = seconds
            model.optimize()
            print(f"MIP status {model.Status}, solutions {model.SolCount}, "
                  f"nodes {int(model.NodeCount)}, seconds {model.Runtime:.2f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("m", type=int)
    parser.add_argument("triples", type=int)
    parser.add_argument("--rounds", type=int, default=4)
    parser.add_argument("--seconds", type=int, default=60, help="time limit for the final MIP")
    parser.add_argument("--bases", nargs="+", type=int, default=(), help="ordered sizes of maximal triple-avoiding sets")
    parser.add_argument("--export", type=Path, help="write a solver model before the final MIP solve")
    args = parser.parse_args()
    if args.rounds < 1 or args.seconds < 1:
        parser.error("rounds and seconds must be positive")
    replay_discovery(args.m, args.triples, args.rounds, args.seconds, args.bases, args.export)
