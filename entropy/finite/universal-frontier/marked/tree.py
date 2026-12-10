"""Screen a hierarchy of marked-rank profiles with a shared rank LP."""
import argparse
from collections import Counter
import json
from pathlib import Path
from time import perf_counter

import gurobipy as gp
from profiles import linear_directions, inequality, marked_masks, model, partitions, rank, union_sizes


def choose_split(indices, counts, marks, fraction):
    """Among integral splits, prefer a balanced split near the LP's marked count."""
    choices = []
    for b in marks:
        values = sorted({counts[i][b] for i in indices})
        for threshold in values[:-1]:
            low = [i for i in indices if counts[i][b] <= threshold]
            imbalance = abs(len(indices) - 2 * len(low)) / len(indices)
            distance = abs(fraction[b] - threshold - 0.5) / (values[-1] - values[0])
            choices.append((imbalance + 0.20 * distance, b, threshold))
    if not choices:
        return None
    _, b, threshold = min(choices)
    return b, threshold


def screen(n, m, triples, limit=8, flat=False, keep_nodes=True, star_degrees=False, three_centers=False):
    if not (15 <= n <= 21 and 135 <= m <= 155 and m % 2 and 0 <= triples <= n // 3):
        raise ValueError("requires 15–21 points, odd size 135–155 and disjoint triples")
    started = perf_counter()
    orders = list(partitions(n, n - 3))
    counts = [Counter(s.bit_count() for s in marked_masks(p)) for p in orders]
    residual = m - n - 2
    source = model(n, m, triples, ())
    ranks = range(3, n - 1)
    marks = range(3, n)
    source.add([(rank.S(b), n - b) for b in ranks], "stars", bb=n)
    if star_degrees:
        # A marked set of size b<n-1 omits one star of size n-b.
        # A row whose union with that mark has size u>b contains its
        # center and exactly u-b-1 of its leaves (rank paper, equation 1).
        k = (m - 1) // 2 - n
        for b in ranks:
            occupied = [(rank.W(a, b, u), u - b - 1) for a in ranks
                        for u in union_sizes(n, a, b) if u > b]
            source.add([(v, 1) for v, _ in occupied] + [(rank.S(b), -k)],
                       "star-centers", b)
            source.add(occupied + [(rank.S(b), -(k-4)*(n-b-1))], "star-leaves", b)
    if three_centers:
        # A member meeting only two star components gives an injection
        # from sets missing both centers into sets containing both.
        for a in ranks:
            leaves = [(rank.W(a, b, u), u-b-1) for b in ranks
                      for u in union_sizes(n, a, b) if u > b+1]
            source.add(leaves + [(rank.F(a), 3-a)], "three-centers", a)
    if (n, m, triples) == (15, 151, 0):
        q4 = [rank.F(4), rank.S(4)]
        source.add([(x, 1) for x in q4], "four-hi", bb=31)
        source.add([(x, -1) for x in q4], "four-lo", bb=-24)

    with gp.Env(empty=True) as env:
        env.setParam("OutputFlag", 0)
        env.start()
        with gp.Model(env=env) as lp:
            lp.Params.Threads = 1
            lp.Params.Method = 1
            lp.Params.DualReductions = 0
            lp.Params.TimeLimit = limit
            variables = {}
            for tag in [*source, *linear_directions(n)]:
                terms, rhs = inequality(n, source, tag, residual)
                coeffs = Counter()
                for key, weight in terms:
                    coeffs[key] += weight
                    if key not in variables:
                        variables[key] = lp.addVar()
                nonzero = [(key, weight) for key, weight in coeffs.items() if weight]
                scale = max((abs(w) for key, w in nonzero), default=1)
                lp.addConstr(gp.LinExpr([w/scale for _, w in nonzero],
                                       [variables[key] for key, _ in nonzero]) <= rhs/scale)

            # One row pair per (a,b) bounds the true product S_b * F_a.
            F = {a: variables[rank.F(a)] for a in ranks}
            S = {b: variables[rank.S(b)] for b in marks}
            pairs = {}
            for a in ranks:
                totals = {}
                for b in marks:
                    totals[b] = gp.quicksum(variables[rank.W(a, b, u)]
                                            for u in union_sizes(n, a, b))
                    pairs[a, b] = lp.addConstr(totals[b] >= 0), lp.addConstr(totals[b] <= 0)
                # Sum the sizes of the nontrivial stars. They occupy at most n points.
                lp.addConstr(gp.quicksum((n-b)*totals[b] for b in ranks) <= n*F[a])

            lp.update()
            built = perf_counter()
            records = []
            candidates = []
            counters = Counter()
            solver_seconds = 0.0
            last_bounds = {}
            def visit(indices, path):
                nonlocal solver_seconds
                for b in marks:
                    bounds = min(counts[i][b] for i in indices), max(counts[i][b] for i in indices)
                    if last_bounds.get(b) == bounds:
                        continue
                    low, high = bounds
                    S[b].LB, S[b].UB = low, high
                    for a in ranks:
                        lrow, urow = pairs[a, b]
                        lp.chgCoeff(lrow, F[a], -low)
                        lp.chgCoeff(urow, F[a], -high)
                    last_bounds[b] = bounds
                lp.optimize()
                runtime = lp.Runtime
                solver_seconds += runtime
                status = lp.Status
                counters[status] += 1
                node = {"path": path, "count": len(indices), "status": status}
                if keep_nodes:
                    records.append(node)
                if status == gp.GRB.INFEASIBLE:
                    return
                chosen = (choose_split(indices, counts, marks, {b: S[b].X for b in marks})
                          if status == gp.GRB.OPTIMAL and len(indices) > 1 else None)
                if chosen is None:
                    candidates.extend(indices)
                    node["survivors"] = indices
                    return
                b, threshold = chosen
                node["split"] = [b, threshold]
                visit([i for i in indices if counts[i][b] <= threshold], path + "0")
                visit([i for i in indices if counts[i][b] > threshold], path + "1")

            if flat:
                for i in range(len(orders)):
                    visit([i], str(i))
            else:
                visit(list(range(len(orders))), "")
            return {"n": n, "members": m, "triples": triples, "flat": flat,
                    "star_degrees": star_degrees, "three_centers": three_centers, "orders": len(orders), "lp_calls": sum(counters.values()),
                    "status_counts": dict(counters), "survivors": sorted(candidates),
                    "setup_seconds": round(built - started, 3),
                    "solver_seconds": round(solver_seconds, 3),
                    "elapsed_seconds": round(perf_counter()-started, 3),
                    "nodes": records}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("n", type=int, choices=range(15,22))
    ap.add_argument("members", type=int)
    ap.add_argument("triples", type=int, nargs="+")
    ap.add_argument("--flat", action="store_true", help="benchmark every star partition separately")
    ap.add_argument("--three-centers", action="store_true", help="each residual member meets at least three stars")
    ap.add_argument("--star-degrees", action="store_true", help="apply residual frequency caps separately by star size")
    ap.add_argument("--seconds", type=float, default=8, help="Gurobi limit per LP")
    ap.add_argument("--out", type=Path, help="write full node records, one JSON object per case")
    args = ap.parse_args()
    if not 135 <= args.members <= 155 or not args.members % 2 or any(j < 0 or j > args.n//3 for j in args.triples):
        ap.error("expected an odd size from 135 through 155 and admissible triple counts")
    stream = args.out.open("w") if args.out else None
    try:
        for j in args.triples:
            rec = screen(args.n, args.members, j, args.seconds, args.flat, bool(stream), args.star_degrees, args.three_centers)
            if stream:
                print(json.dumps(rec, separators=(",",":")), file=stream, flush=True)
            print(json.dumps({key:value for key,value in rec.items() if key!="nodes"}), flush=True)
    finally:
        if stream:
            stream.close()
