"""Solve one fixed-size rank relaxation and try to certify the result."""
import argparse
from collections import Counter
from fractions import Fraction
import gzip
import json
from pathlib import Path

import gurobipy as gp
from gurobipy import GRB

from check import HERE, inequality, model, verify


def directions_on(n, minimum_five):
    with gzip.open(HERE / "certificates.json.gz", "rt") as source:
        certificates = json.load(source)
    tags = {
        tuple(tag)
        for key, terms in certificates.items() if int(key.split("-", 1)[0]) == n
        for tag, _ in terms if tag[0] in ("en", "gram")
    }
    if minimum_five:
        with gzip.open(HERE / "minimum-five.json.gz", "rt") as source:
            for terms in json.load(source).values():
                tags.update(tuple(tag) for tag, _ in terms if tag[0] in ("en", "gram"))
    return sorted(tags)


def solve(n, m, triples, bases, minimum_five=False):
    rows = model(n, m, triples, bases, minimum_five)
    residual = m - n - 2
    directions = directions_on(n, minimum_five)
    tags = list(rows) + directions
    with gp.Env(empty=True) as env:
        env.setParam("OutputFlag", 0)
        env.start()
        with gp.Model(env=env) as lp:
            lp.Params.Threads = 1
            lp.Params.Method = 1
            lp.Params.InfUnbdInfo = 1
            lp.Params.DualReductions = 0
            variables = {}
            constraints = []
            for tag in tags:
                terms, rhs = inequality(n, rows, tag, residual)
                coefficients = Counter()
                for key, c in terms:
                    coefficients[key] += c
                coefficients = {key: c for key, c in coefficients.items() if c}
                if not coefficients and rhs >= 0:
                    continue
                scale = max((abs(c) for c in coefficients.values()), default=1)
                for key in coefficients:
                    if key not in variables:
                        variables[key] = lp.addVar(lb=0)
                expr = gp.LinExpr(
                    [c / scale for c in coefficients.values()],
                    [variables[key] for key in coefficients],
                )
                constraint = lp.addConstr(expr <= rhs / scale)
                constraints.append((tag, constraint, scale))
            lp.optimize()
            if lp.Status != GRB.INFEASIBLE:
                raise SystemExit(f"No infeasibility ray returned (Gurobi status {lp.Status}).")
            ray = [(tag, Fraction(c.FarkasDual) / scale) for tag, c, scale in constraints
                   if c.FarkasDual > 0]
    if not ray:
        raise SystemExit("No positive multipliers in the solver ray.")
    largest = max(w for _, w in ray)
    for digits in (20, 35, 60, 100):
        prices = [(tag, round(10**digits * w / largest)) for tag, w in ray]
        positive = [(tag, value) for tag, value in prices if value]
        try:
            verify(n, m, triples, bases, positive, minimum_five)
        except ValueError:
            continue
        return positive, len(directions)
    raise SystemExit("The rounded ray did not pass exact verification.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, choices=range(15, 19))
    parser.add_argument("m", type=int)
    parser.add_argument("--minimum-five", action="store_true", help="on fifteen points assume all nonempty sets have size at least five")
    parser.add_argument("triples", type=int)
    parser.add_argument("--bases", nargs="+", type=int, metavar="SIZE",
                        help="sizes of the maximal disjoint sets for all triples (n=15 only)")
    parser.add_argument("--output", type=Path, help="save the newly verified rows and prices as JSON")
    args = parser.parse_args()
    if args.minimum_five and (args.n != 15 or args.triples != 0 or args.bases):
        parser.error("--minimum-five requires n=15, zero triples and no base sizes")
    upper = 511 if args.minimum_five else 155
    if args.m % 2 == 0 or not 135 <= args.m <= upper:
        parser.error(f"m must be odd and between 135 and {upper} for this relaxation")
    if not 0 <= args.triples <= args.n // 3:
        parser.error("triple count is outside the disjoint-triple range")
    bases = tuple(sorted(args.bases or ()))
    if bases and (args.n != 15 or len(bases) != args.triples or not all(8 <= r <= 12 for r in bases)):
        parser.error("a profile requires n=15 and one size from 8 through 12 for each triple")
    proof, directions = solve(args.n, args.m, args.triples, bases, args.minimum_five)
    print(f"Verified fresh certificate for n={args.n}, m={args.m}, J={args.triples}, "
          f"bases={bases}, using {len(proof)} positive multipliers "
          f"({directions} archived entropy and Gram directions available).")
    if args.output:
        args.output.write_text(json.dumps(proof, separators=(",", ":")) + "\n")
