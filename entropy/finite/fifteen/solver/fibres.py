"""Produce solver-based supporting inequalities for occupied anchored trace families."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from functools import lru_cache
import json
import math
from pathlib import Path

import gurobipy as gp
from gurobipy import GRB


@lru_cache(None)
def local_scores(name, outside_class, pure):
    # Outside classes 0,1,2,3 represent exact outside sizes, 4 means at least four.
    with (
        Path(__file__).resolve().parent.parent / "triples/sharp" / f"{name}.json"
    ).open() as f:
        source = json.load(f)
    w = source["weights"]
    k = len(w)
    top = (1 << k) - 1
    generators = set(source["triples"])
    costs = [sum(w[i] for i in range(k) if s >> i & 1) for s in range(1 << k)]
    with gp.Env(empty=True) as env:
        env.setParam("OutputFlag", 0)
        env.start()
        with gp.Model(env=env) as lp:
            lp.Params.Threads = 1
            lp.Params.MIPGap = 0
            lp.Params.TimeLimit = 3
            x = lp.addVars(1 << k, vtype=GRB.BINARY)
            x[top].LB = 1
            x[0].LB = x[0].UB = int(pure)
            for a in range(1, 1 << k):
                if 0 < a.bit_count() + outside_class <= 3 and not (
                    outside_class == 0 and a in generators
                ):
                    x[a].UB = 0
                if outside_class == 0 and a in generators:
                    x[a].LB = 1
            for a in range(1 << k):
                for g in generators:
                    if (a | g) != a:
                        lp.addConstr(x[a] <= x[a | g])
                for b in range(a):
                    u = a | b
                    if u != a and u != b:
                        lp.addConstr(x[a] + x[b] - x[u] <= 1)
            window = [
                Fraction(z, 32)
                for z in (0, 6, 9, 11, 13, 14, 15, 16, 17, 18, 19, 21, 24, 28, 32)
            ]
            slopes = sorted(
                set([source["threshold"]] + [round(v * sum(w)) for v in window])
            )
            scores = {}
            for slope in slopes:
                lp.setObjective(
                    gp.quicksum((c - slope) * x[i] for i, c in enumerate(costs)),
                    GRB.MINIMIZE,
                )
                lp.optimize()
                if lp.Status not in (GRB.OPTIMAL, GRB.TIME_LIMIT):
                    raise RuntimeError(
                        f"unexpected local status {lp.Status} for {name} {outside_class} {pure}"
                    )
                # The objective is integral. Allow a small numerical tolerance before rounding up.
                scores[slope] = math.ceil(lp.ObjBound - 1e-5)
            return scores, costs


def subpatterns(parts):
    source = Path(__file__).resolve().parent.parent / "triples/sharp"
    offset = 0
    for parent in sorted(parts):
        data = json.loads((source / f"{parent}.json").read_text())
        for name in sorted({"P1", "D2", "P2", parent}):
            template = json.loads((source / f"{name}.json").read_text())
            k = len(template["weights"])
            for edges in combinations(data["triples"], len(template["triples"])):
                support = 0
                for edge in edges:
                    support |= edge
                if support.bit_count() != k:
                    continue
                points = [i for i in range(support.bit_length()) if support >> i & 1]
                for order in permutations(points):
                    mapped = {
                        sum(1 << order[i] for i in range(k) if t >> i & 1)
                        for t in template["triples"]
                    }
                    if mapped == set(edges):
                        yield name, tuple(offset + i for i in order)
                        break
        offset += len(data["weights"])


def strengthen(model, parts, row_type, means, sizes, subcomponents=False):
    """Condition the trace inequality on purity, averaging over labelled families."""
    if subcomponents:
        anchors = sorted(set(subpatterns(parts)))
    else:
        anchors = []
        offset = 0
        for name in sorted(parts):
            anchors.append((name, tuple(range(offset, offset + sizes[name]))))
            offset += sizes[name]
    triples = []
    offset = 0
    source = Path(__file__).resolve().parent.parent / "triples/sharp"
    for name in sorted(parts):
        data = json.loads((source / f"{name}.json").read_text())
        triples.extend(t << offset for t in data["triples"])
        offset += sizes[name]
    seen = set()
    for name, axes in anchors:
        a = len(axes)
        embed = [
            sum(1 << axes[i] for i in range(a) if t >> i & 1) for t in range(1 << a)
        ]
        outside = ((1 << 15) - 1) ^ embed[-1]
        e = outside
        while True:
            level = min(e.bit_count(), 4)
            modes = (
                ("pure",)
                if level == 0
                else ("impure",)
                if level in (1, 2)
                else ("pure", "impure")
            )
            # A triple crossing this subcomponent might appear at the outside index
            # of one or two of its points. In that case relax the low-rank exclusions.
            low = level
            if level in (1, 2) and any(t & outside == e for t in triples):
                low = 4
            indices = tuple(row_type[e | t] for t in embed)
            key = (name, low, modes, indices)
            if key not in seen:
                seen.add(key)
                scores = {
                    mode: local_scores(name, low, mode == "pure") for mode in modes
                }
                bounds, costs = next(iter(scores.values()))
                for slope in bounds:
                    coefficients = Counter()
                    for j, c in zip(indices, costs):
                        coefficients[j] += c - slope
                    pure = scores["pure"][0][slope] if "pure" in scores else 0
                    imp = scores["impure"][0][slope] if "impure" in scores else 0
                    coefficients[indices[-1]] -= imp
                    coefficients[indices[0]] -= pure - imp
                    model.addConstr(
                        gp.quicksum(c * means[j] for j, c in coefficients.items() if c)
                        >= 0
                    )
            if e == 0:
                break
            e = (e - 1) & outside
