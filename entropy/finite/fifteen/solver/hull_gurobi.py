"""Test full P1, D2 and P2 trace polytopes against a layer's original linear model."""

import argparse
import csv
from pathlib import Path
import sys
import tempfile
import time

import gurobipy as gp
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from hull_check import COMPONENTS, catalogue, component, subsets
from fibres import subpatterns
import layers


def build_fibres(model, means, parts, ids, required, forbidden):
    fibres = []
    matrices = {}
    rng = np.random.default_rng(173)
    available = [(name, axes) for name, axes in subpatterns(parts) if name in COMPONENTS]
    # A three-triple connected component is larger than our supported local
    # catalogues. Use its maximal supported proper subcomponents.
    anchors = [(name, axes) for name, axes in available
               if not any(set(axes) < set(larger) for _, larger in available)]
    by_name = {}
    for name, axes in anchors:
        _, _, local_orbits = component(name)
        support = sum(1 << axis for axis in axes)
        embed = [sum(1 << axis for j, axis in enumerate(axes) if (s >> j) & 1)
                 for s in range(1 << len(axes))]
        signatures = by_name.setdefault(name, set())
        for e in subsets(layers.TOP ^ support):
            # Individual means in a proper subcomponent need not coincide.
            signatures.add(tuple(tuple(sorted(ids[e | embed[t]] for t in orbit))
                                 for orbit in local_orbits))
    for name, signatures in sorted(by_name.items()):
        profiles = np.asarray(sorted(catalogue(name)), dtype=np.int16)
        for groups in sorted(signatures):
            fixed = tuple((j, sum(g in required for g in row), sum(g not in forbidden for g in row))
                          for j, row in enumerate(groups)
                          if any(g in required or g in forbidden for g in row))
            key = name, fixed
            if key not in matrices:
                keep = np.ones(len(profiles), dtype=bool)
                for j, lo, hi in fixed:
                    keep &= (lo <= profiles[:, j]) & (profiles[:, j] <= hi)
                matrices[key] = profiles[keep].astype(float)
            matrix = matrices[key]
            convex = model.addConstr(gp.LinExpr() <= 1)
            match = []
            for row in groups:
                plus = model.addVar(obj=1)
                minus = model.addVar(obj=1)
                match.append(model.addConstr(plus - minus == gp.quicksum(means[g] for g in row)))
            active = set()
            if len(matrix):
                for _ in range(16):
                    z = int(np.argmax(matrix @ rng.normal(size=len(groups))))
                    if z not in active:
                        model.addVar(column=gp.Column([1, *matrix[z]], [convex, *match]))
                        active.add(z)
            fibres.append((matrix, convex, match, active, groups))
    return fibres


def solve(env, mps_path, parts, limit, seconds, export_master, export_cuts):
    raw, ids, triples = layers.layers(parts)
    counts = [size for _, _, size in raw]
    closure = {0, layers.TOP}
    for triple in triples:
        closure |= {s | triple for s in closure}
    required = {ids[s] for s in closure}
    forbidden = {ids[s] for s in range(1, layers.TOP + 1)
                 if s.bit_count() < 3 or (s.bit_count() == 3 and s not in triples)}
    with gp.read(str(mps_path), env) as model:
        model.Params.Threads = 1
        model.Params.Method = 1
        model.Params.FeasibilityTol = 1e-9
        model.Params.OptimalityTol = 1e-9
        means = [model.getVarByName(f"C{j}") / counts[j] for j in range(len(counts))]
        fibres = build_fibres(model, means, parts, ids, required, forbidden)
        print(f"Ground orbits {len(counts)}, distinct exterior slices {len(fibres)}", flush=True)
        start = time.process_time()
        for iteration in range(limit):
            if seconds is not None:
                remaining = seconds - (time.process_time() - start)
                if remaining <= 0:
                    return "TIME_LIMIT", iteration, None
                model.Params.TimeLimit = remaining
            model.optimize()
            if model.Status == gp.GRB.INFEASIBLE:
                return "INFEASIBLE_BASE_LP", iteration, None
            if model.Status != gp.GRB.OPTIMAL:
                return f"SOLVER_STATUS_{model.Status}", iteration, None
            if model.ObjVal < 1e-8:
                if export_master:
                    model.write(str(export_master))
                return "FEASIBLE_RELAXATION", iteration, model.MaxVio

            # Each missing column enters one slice. Its reduced-cost violation
            # can be offset by decreasing that slice's convexity multiplier.
            # The weighted columns have total mass at most one in that slice.
            error = 0.0
            additions = []
            for matrix, convex, match, active, _ in fibres:
                if not len(matrix):
                    continue
                cost = matrix @ np.asarray([row.Pi for row in match]) + convex.Pi
                error += max(0.0, cost.max())
                n = min(4, len(cost))
                for z in np.argpartition(cost, -n)[-n:]:
                    if z not in active and cost[z] > 1e-8:
                        additions.append((matrix, convex, match, active, int(z)))
            lower = model.ObjVal - error
            if lower > 1e-6:
                if export_cuts:
                    with gp.read(str(mps_path), env) as outer:
                        orbit = [outer.getVarByName(f"C{j}") / counts[j] for j in range(len(counts))]
                        for matrix, _, match, _, groups in fibres:
                            weights = np.rint(10**6 * np.asarray([r.Pi for r in match])).astype(np.int64)
                            if not weights.any():
                                continue
                            # At most 32 local traces and each rounded weight
                            # is bounded by the unit cost of its two artificials.
                            bound = max(0, (matrix.astype(np.int64) @ weights).max(initial=0))
                            value = gp.quicksum(int(w) * orbit[g] for row, w in zip(groups, weights)
                                                for g in row if w)
                            outer.addConstr(value <= int(bound))
                        outer.write(str(export_cuts))
                return "NUMERICAL_POSITIVE_PHASE_I_BOUND", iteration, lower
            if not additions:
                return "INCONCLUSIVE_PRICING_TOLERANCE", iteration, lower
            for matrix, convex, match, active, z in additions:
                model.addVar(column=gp.Column([1, *matrix[z]], [convex, *match]))
                active.add(z)
        return "ITERATION_LIMIT", limit, None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("index", type=int, help="zero-based surviving-pattern index from layers.py")
    parser.add_argument("--mps", type=Path, help="optional subcomponent MPS exported for this index")
    parser.add_argument("--iterations", type=int, default=200)
    parser.add_argument("--seconds", type=int, help="CPU budget for pricing and LPs after model construction")
    parser.add_argument("--export-master", type=Path, help="write a feasible restricted master for another solver")
    parser.add_argument("--export-cuts", type=Path, help="export the base LP with valid local support rows at a positive phase-I bound")
    args = parser.parse_args()
    with (HERE.parent / "triples/patterns_15.csv").open() as f:
        patterns = [row["components"].split() for row in csv.DictReader(f)
                    if row["passes_path_exclusion"] == "1"]
    if not 0 <= args.index < len(patterns):
        parser.error("the index is outside the pattern census")
    parts = sorted(patterns[args.index])
    with tempfile.TemporaryDirectory() as tmp, gp.Env(empty=True) as env:
        env.setParam("OutputFlag", 0)
        env.start()
        path = args.mps or Path(tmp) / "layer.mps"
        if not args.mps:
            layers.solve(parts, 20, False, env, True, True, path)
        print(args.index, parts, *solve(env, path, parts, args.iterations, args.seconds, args.export_master, args.export_cuts))


if __name__ == "__main__":
    main()
