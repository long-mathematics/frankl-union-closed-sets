"""Size-free Gurobi relaxation for the 49 admissible fifteen-point triple layers."""

import argparse
import csv
from collections import Counter, defaultdict
from functools import cache
from itertools import permutations
from pathlib import Path

import gurobipy as gp
from gurobipy import GRB

HERE = Path(__file__).resolve().parent
N = 15
TOP = (1 << N) - 1
PATTERNS = {
    "P1": ("123",),
    "P2": ("123", "345"),
    "D2": ("123", "124"),
    "P3": ("123", "345", "567"),
    "D3": ("123", "124", "356"),
}


def submasks(mask):
    s = mask
    while True:
        yield s
        if not s:
            break
        s = (s - 1) & mask


@cache
def canonical(type_name):
    edges = frozenset(sum(1 << (int(i) - 1) for i in e) for e in PATTERNS[type_name])
    size = max(e.bit_length() for e in edges)
    permutations_on_points = []
    for p in permutations(range(size)):
        image = [
            sum(1 << p[i] for i in range(size) if s >> i & 1) for s in range(1 << size)
        ]
        if {image[e] for e in edges} == edges:
            permutations_on_points.append(image)
    return (
        size,
        edges,
        [min(p[s] for p in permutations_on_points) for s in range(1 << size)],
    )


def layers(parts):
    blocks, triples = [], []
    offset = 0
    for p in sorted(parts):
        k, local, images = canonical(p)
        blocks.append((p, offset, (1 << k) - 1, images))
        triples.extend(e << offset for e in local)
        offset += k
    groups = {}
    membership = []
    for s in range(1 << N):
        signature = tuple(
            sorted(
                (p, images[(s >> offset_i) & mask])
                for p, offset_i, mask, images in blocks
            )
        )
        key = (signature, (s >> offset).bit_count())
        if key not in groups:
            groups[key] = [len(groups), s, 0]
        groups[key][2] += 1
        membership.append(groups[key][0])
    return list(groups.values()), membership, triples


def local_cap(n, k):
    caps = {
        3: {3: 1, 4: 2},
        4: {4: 1, 5: 4, 6: 6, 7: 9, 8: 11},
        5: {5: 1, 6: 6, 7: 13},
        6: {6: 1, 7: 7, 8: 25},
    }
    if n < k:
        return 0
    if k == 3:
        return 1 if n == 3 else n // 2
    if n in caps[k]:
        return caps[k][n]
    return n * local_cap(n - 1, k) // (n - k)


def solve(parts, seconds, integers, env, use_fibres, subcomponents=False, export=None):
    groups, row_type, triples = layers(parts)
    forced = {0, TOP}
    for t in triples:
        forced.update(a | t for a in tuple(forced))
    known = {row_type[s] for s in forced}
    layer = set(triples)
    model = gp.Model(env=env)
    try:
        model.Params.OutputFlag = 0
        model.Params.Threads = 1
        model.Params.TimeLimit = seconds
        v = [
            model.addVar(ub=count, vtype=GRB.INTEGER if integers else GRB.CONTINUOUS)
            for i, s, count in groups
        ]
        means = [v[i] / count for i, s, count in groups]
        for i, s, count in groups:
            if i in known:
                v[i].LB = count
            elif s and (s.bit_count() < 3 or (s.bit_count() == 3 and s not in layer)):
                v[i].UB = 0
        total = gp.quicksum(v)
        model.addConstr(total >= 147)
        model.addConstr(total <= 11605)
        for k, lo in ((5, 30), (6, 55)):
            model.addConstr(
                gp.quicksum(v[i] for i, s, c in groups if 3 <= s.bit_count() <= k) >= lo
            )
        # Equal means follow by uniformly relabeling the entire family, including its rows.
        for bit in range(N):
            frequencies = Counter(row_type[s] for s in range(1 << N) if s >> bit & 1)
            model.addConstr(
                2 * gp.quicksum(c * means[i] for i, c in frequencies.items())
                <= total - 1
            )
        # Inclusion under unions with the required triples, across all labelled rows.
        arcs = {
            (row_type[s], row_type[s | t])
            for s in range(1 << N)
            for t in triples
            if s | t != s
        }
        for i, j in arcs:
            if i != j:
                model.addConstr(means[i] <= means[j])
        for i, u, count in groups:
            k = u.bit_count()
            if k < 4:
                continue
            buckets = defaultdict(Counter)
            for s in submasks(u):
                b = s.bit_count()
                if 3 <= b < k and (b <= 6 or b == k - 1):
                    buckets[b][row_type[s]] += 1
            for b, h in buckets.items():
                before = local_cap(k - 1, b) if b <= 6 else 1
                after = local_cap(k, b) if b <= 6 else k
                model.addConstr(
                    gp.quicksum(c * means[j] for j, c in h.items())
                    <= before + (after - before) * means[i]
                )
        # Strictly rare triples require at least 32 nonempty members avoiding them.
        for t in triples:
            h = Counter(row_type[s] for s in submasks(TOP ^ t) if s)
            avoiding = gp.quicksum(c * means[j] for j, c in h.items())
            model.addConstr(avoiding >= 32)
            if use_fibres:
                impure_counts = Counter()
                for e in submasks(TOP ^ t):
                    impure_counts[row_type[e | t]] += 1
                    impure_counts[row_type[e]] -= 1
                impure = gp.quicksum(
                    c * means[j] for j, c in impure_counts.items() if c
                )
                model.addConstr(total + 7 + 2 * impure <= 8 * avoiding)
            for q in range(N):
                if t >> q & 1:
                    continue
                h = Counter(row_type[s] for s in submasks(TOP ^ (t | 1 << q)) if s)
                model.addConstr(gp.quicksum(c * means[j] for j, c in h.items()) >= 14)
        if use_fibres:
            from fibres import strengthen

            strengthen(
                model,
                parts,
                row_type,
                means,
                {p: canonical(p)[0] for p in parts},
                subcomponents,
            )
        if export is not None:
            model.write(str(export))
            return "EXPORTED", len(groups), model.NumConstrs, 0, 0
        model.optimize()
        return (
            {
                GRB.INFEASIBLE: "INFEASIBLE",
                GRB.OPTIMAL: "FEASIBLE_RELAXATION",
                GRB.TIME_LIMIT: "TIME_LIMIT",
            }.get(model.Status, model.Status),
            len(groups),
            model.NumConstrs,
            model.NodeCount,
            model.Runtime,
        )
    finally:
        model.dispose()


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--seconds", type=float, default=3)
    p.add_argument("--subcomponents", action="store_true")
    p.add_argument("--fibres", action="store_true")
    p.add_argument("--integer", action="store_true")
    p.add_argument("--index", type=int)
    p.add_argument(
        "--export", type=Path, help="export one model in MPS format without solving it"
    )
    args = p.parse_args()
    if args.export and args.index is None:
        p.error("--export requires a single --index")
    with (HERE.parent / "triples/patterns_15.csv").open() as f:
        patterns = [
            r["components"].split()
            for r in csv.DictReader(f)
            if r["passes_path_exclusion"] == "1"
        ]
    with gp.Env(empty=True) as env:
        env.setParam("OutputFlag", 0)
        env.start()
        for i, parts in enumerate(patterns):
            if args.index is None or i == args.index:
                print(
                    i,
                    "-".join(parts) or "empty",
                    *solve(
                        parts,
                        args.seconds,
                        args.integer,
                        env,
                        args.fibres or args.subcomponents,
                        args.subcomponents,
                        args.export,
                    ),
                    flush=True,
                )
