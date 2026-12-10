"""Search for a strict counterexample with Gurobi, separating union closure lazily."""

import argparse
from itertools import combinations
import time

import gurobipy as gp
from gurobipy import GRB


def bits(mask):
    while mask:
        b = mask & -mask
        yield b
        mask ^= b


def union_violations(selected, n):
    """Return valid cuts x[union] >= sum(x[generators]) - len(generators) + 1."""
    size = 1 << n
    covered = [s if s in selected else 0 for s in range(size)]
    for i in range(n):
        bit = 1 << i
        for s in range(size):
            if s & bit:
                covered[s] |= covered[s ^ bit]
    cuts = []
    for s in range(1, size):
        if s in selected or covered[s] != s:
            continue
        generators = []
        seen = 0
        for p in bits(s):
            if seen & p:
                continue
            a = s
            for axis in bits(s ^ p):
                if covered[a ^ axis] & p:
                    a ^= axis
            assert a in selected
            generators.append(a)
            seen |= a
        assert len(generators) >= 2 and seen == s
        cuts.append((s, generators))
        if len(cuts) == 256:
            break
    return cuts


def add_sections(model, variables, n, depth):
    """Every nontrivial fixed-coordinate fibre has at most n-1 free points."""
    coords = [1 << i for i in range(n)]
    counts = {}
    for d in range(depth + 2):
        for axes in combinations(coords, d):
            subset = sum(axes)
            count = model.addVar(ub=2 ** (n - d))
            counts[subset] = count
            model.addConstr(
                count
                == gp.quicksum(
                    variables[s] for s in range(1 << n) if s & subset == subset
                )
            )

    def section(present, absent):
        terms = []
        subset = absent
        while True:
            terms.append(
                (-1 if subset.bit_count() % 2 else 1) * counts[present | subset]
            )
            if not subset:
                return gp.quicksum(terms)
            subset = (subset - 1) & absent

    for d in range(1, depth + 1):
        for fixed in combinations(coords, d):
            fixed_mask = sum(fixed)
            present = fixed_mask
            while True:
                absent = fixed_mask ^ present
                total = section(present, absent)
                small = model.addVar(vtype=GRB.BINARY)
                model.addGenConstrIndicator(small, 1, total <= 1)
                witnesses = [small]
                for i in coords:
                    if i & fixed_mask:
                        continue
                    w = model.addVar(vtype=GRB.BINARY)
                    model.addGenConstrIndicator(
                        w, 1, 2 * section(present | i, absent) >= total
                    )
                    witnesses.append(w)
                model.addConstr(gp.quicksum(witnesses) >= 1)
                if not present:
                    break
                present = (present - 1) & fixed_mask
    return counts


def solve(n, depth, minimum, seconds, threads, known_bounds):
    with gp.Env(empty=True) as env:
        env.setParam("OutputFlag", 0)
        env.start()
        with gp.Model(env=env) as model:
            model.Params.Threads = threads
            model.Params.TimeLimit = seconds
            model.Params.LazyConstraints = 1
            x = model.addVars(1 << n, vtype=GRB.BINARY)
            x[0].LB = 1
            x[(1 << n) - 1].LB = 1
            if minimum:
                x[(1 << minimum) - 1].LB = 1
                for s in range(1, 1 << n):
                    if s.bit_count() < minimum:
                        x[s].UB = 0
                # Union with the named anchor is always present for any selected row.
                anchor = (1 << minimum) - 1
                for s in range(1 << n):
                    if (s | anchor) != s:
                        model.addConstr(x[s] <= x[s | anchor])
            else:
                for s in range(1, 1 << n):
                    if s.bit_count() <= 2:
                        x[s].UB = 0
            started = time.monotonic()
            counts = add_sections(model, x, n, depth)
            total = counts[0]
            for i in range(n):
                model.addConstr(2 * counts[1 << i] <= total - 1)
            if known_bounds:
                model.addConstr(total >= (245 if minimum == 5 else 147))
                model.addConstr(total <= (5816 if minimum == 5 else 11605))
                for top, bound in ((5, 30), (6, 55)):
                    model.addConstr(
                        gp.quicksum(
                            x[s] for s in range(1, 1 << n) if s.bit_count() <= top
                        )
                        >= bound
                    )
                if minimum in (4, 5):
                    layer = gp.quicksum(
                        x[s] for s in range(1 << n) if s.bit_count() == minimum
                    )
                    model.addConstr(layer <= (138 if minimum == 4 else 991))
                    if minimum == 5:
                        model.addConstr(layer >= 53)
            variables = list(x.values())
            model.update()
            print(
                f"n={n} minimum={minimum} section depth={depth} bounds={known_bounds} "
                f"variables={model.NumVars} linear rows={model.NumConstrs} "
                f"indicators={model.NumGenConstrs} setup={time.monotonic() - started:.2f}s",
                flush=True,
            )
            violations = 0
            error = []

            def callback(solver, where):
                nonlocal violations
                if where != GRB.Callback.MIPSOL:
                    return
                try:
                    selected = {
                        s
                        for s, v in enumerate(solver.cbGetSolution(variables))
                        if v > 0.5
                    }
                    for target, generators in union_violations(selected, n):
                        solver.cbLazy(
                            gp.quicksum(x[g] for g in generators) - x[target]
                            <= len(generators) - 1
                        )
                        violations += 1
                except Exception as exc:
                    error.append(exc)
                    solver.terminate()

            model.optimize(callback)
            if error:
                raise error[0]
            names = {
                GRB.INFEASIBLE: "INFEASIBLE",
                GRB.TIME_LIMIT: "TIME_LIMIT",
                GRB.OPTIMAL: "OPTIMAL",
            }
            print(
                f"status={names.get(model.Status, model.Status)} solutions={model.SolCount} "
                f"nodes={model.NodeCount:g} lazy cuts={violations} solver time={model.Runtime:.2f}s"
            )
            if model.SolCount:
                selected = [s for s in range(1 << n) if x[s].X > 0.5]
                members = set(selected)
                assert all((a | b) in members for a in selected for b in selected)
                assert all(
                    2 * sum((s >> i) & 1 for s in selected) < len(selected)
                    for i in range(n)
                )
                print("counterexample masks", selected)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("n", type=int, choices=range(2, 16))
    p.add_argument("--minimum", type=int)
    p.add_argument("--sections", type=int, choices=range(3), default=1)
    p.add_argument("--seconds", type=float, default=120)
    p.add_argument("--threads", type=int, default=1)
    p.add_argument(
        "--known-bounds",
        action="store_true",
        help="use the prior certified fifteen-point bounds",
    )
    a = p.parse_args()
    if a.known_bounds and a.n != 15:
        p.error("the archived bounds apply on 15 points")
    if a.minimum is not None and not 1 <= a.minimum <= a.n:
        p.error("invalid minimum")
    solve(a.n, a.sections, a.minimum, a.seconds, a.threads, a.known_bounds)
