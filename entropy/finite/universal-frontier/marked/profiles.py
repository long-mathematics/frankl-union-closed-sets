"""Test compressed column orders and exact incidences with all maximal avoiding sets."""

import argparse
from collections import Counter, defaultdict
from itertools import groupby, combinations_with_replacement, product
from math import comb, factorial
from pathlib import Path
import sys
import json
import gurobipy as gp

HERE = Path(__file__).resolve().parent
FINITE = HERE.parents[1]
sys.path.insert(0, str(FINITE / "rank-extension"))
from discover import directions_on
from check import model, rank, inequality, union_sizes


def partitions(n, maximum):
    if n == 0:
        yield ()
    for k in range(min(n, maximum), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def marked_masks(parts):
    n = sum(parts)
    top = (1 << n) - 1
    marks = [top]
    offset = 0
    for size in parts:
        marks.append(top ^ (((1 << size) - 1) << offset))
        marks.extend(top ^ (1 << bit) for bit in range(offset + 1, offset + size))
        offset += size
    return marks


def profiles(parts):
    groups = []
    for k, copies in groupby(parts):
        count = len(tuple(copies))
        states = []
        for configuration in combinations_with_replacement(range(k + 1), count):
            orbit = factorial(count)
            for state, repeat in Counter(configuration).items():
                orbit //= factorial(repeat)
            mask = 0
            for i, state in enumerate(configuration):
                if state:
                    mask |= ((1 << state) - 1) << (i * k)
                    orbit *= comb(k - 1, state - 1)
            states.append((mask, orbit))
        groups.append((k * count, states))
    for combination in product(*(states for _, states in groups)):
        mask = off = 0
        weight = 1
        for (length, _), (s, size) in zip(groups, combination):
            mask |= s << off
            off += length
            weight *= size
        yield mask, weight


def solve(n, m, j, indices, limit, output, q4=None):
    residual = m - n - 2
    src = model(n, m, j, ())
    tags = list(src) + directions_on(n, False)
    active = [inequality(n, src, t, residual) for t in tags]
    if (n, m, j) == (15, 151, 0):
        four_terms = [(rank.F(4), 1), (rank.S(4), 1)]
        lo = hi = q4
        if q4 is None:
            lo, hi = 23, 32
        active.extend(((four_terms, hi), ([(v, -w) for v, w in four_terms], -lo)))
        if q4 is not None:
            for a in range(3, n - 1):
                terms = [
                    (key, 1)
                    for u in union_sizes(n, a, 4)
                    for key in (rank.k(a, 4, u), rank.W(a, 4, u))
                ]
                terms.append((rank.F(a), -q4))
                active.extend(((terms, 0), ([(key, -w) for key, w in terms], 0)))
    active.append(([(rank.S(a), n - a) for a in range(3, n - 1)], n))
    with gp.Env(empty=True) as env:
        env.setParam("OutputFlag", 0)
        env.start()
        with gp.Model(env=env) as master:
            master.Params.Threads = 1
            master.Params.Method = 1
            master.Params.DualReductions = 0
            master.Params.TimeLimit = limit
            variables = {}
            for terms, rhs in active:
                c = Counter()
                for key, w in terms:
                    c[key] += w
                scale = max((abs(w) for w in c.values()), default=1) or 1
                for key in c:
                    if key not in variables:
                        variables[key] = master.addVar()
                master.addConstr(
                    gp.quicksum(w / scale * variables[key] for key, w in c.items() if w)
                    <= rhs / scale
                )
            orders = list(partitions(n, n - 3))
            selected = [orders[i] for i in indices] if indices is not None else orders
            for parts in selected:
                idx = orders.index(parts)
                marks = marked_masks(parts)
                markset = set(marks)
                counts = Counter(s.bit_count() for s in marks)
                for a in range(3, n + 1):
                    x = variables[rank.S(a)]
                    x.LB = x.UB = counts[a]
                master.optimize()
                record = {
                    "n": n,
                    "q4": q4,
                    "members": m,
                    "triples": j,
                    "index": idx,
                    "parts": parts,
                    "fixed_marks": master.Status,
                }
                if master.Status == gp.GRB.OPTIMAL:
                    extra = []
                    pop = []
                    active_pop = {}
                    byrank = defaultdict(list)
                    byunion = defaultdict(list)
                    for s, w in profiles(parts):
                        a = s.bit_count()
                        if not 3 <= a <= n - 2 or s in markset or (a == 3 and not j):
                            continue
                        x = master.addVar(ub=w)
                        pop.append(x)
                        active_pop[s] = x
                        byrank[a].append(x)
                        sig = Counter(
                            (b.bit_count(), (s | b).bit_count()) for b in marks
                        )
                        for (b, u), k in sig.items():
                            byunion[a, b, u].append(k * x)
                    for a in range(3, n - 1):
                        extra.append(
                            master.addConstr(
                                variables[rank.F(a)] == gp.quicksum(byrank[a])
                            )
                        )
                        for b in range(3, n + 1):
                            for u in union_sizes(n, a, b):
                                key = rank.W(a, b, u)
                                if key in variables:
                                    extra.append(
                                        master.addConstr(
                                            variables[key]
                                            == gp.quicksum(byunion[a, b, u])
                                        )
                                    )
                    master.optimize()
                    record["marked_profiles"] = master.Status
                    if master.Status == gp.GRB.OPTIMAL:
                        orbit_means = {}
                        for s, w in profiles(parts):
                            orbit_means[s] = (
                                1
                                if s == 0 or s in markset
                                else (active_pop[s] / w if s in active_pop else 0)
                            )
                        offsets = []
                        offset = 0
                        for size, same_sizes in groupby(parts):
                            copies = len(tuple(same_sizes))
                            offsets.append((size, copies, offset))
                            offset += size * copies

                        def representative(mask):
                            result = 0
                            for size, copies, offset in offsets:
                                states = []
                                for j0 in range(copies):
                                    block = (mask >> (offset + j0 * size)) & (
                                        (1 << size) - 1
                                    )
                                    assert not block or block & 1
                                    states.append(block.bit_count())
                                for j0, state in enumerate(sorted(states)):
                                    result |= ((1 << state) - 1) << (offset + j0 * size)
                            return result

                        arcs = set()
                        for s, value in orbit_means.items():
                            if isinstance(value, int) and value == 0:
                                continue
                            for a0 in marks:
                                u = representative(s | a0)
                                if u != s:
                                    arcs.add((s, u))
                            for size, copies, offset in offsets:
                                for j0 in range(copies):
                                    center = offset + j0 * size
                                    if not ((s >> center) & 1):
                                        continue
                                    for l0 in range(center + 1, center + size):
                                        if not ((s >> l0) & 1):
                                            arcs.add((s, representative(s | (1 << l0))))
                        for s, u in arcs:
                            left, right = orbit_means[s], orbit_means[u]
                            if not isinstance(left, int) or not isinstance(right, int):
                                extra.append(master.addConstr(left <= right))
                            else:
                                assert left <= right
                        # Each individual nonmaximal leaf has residual degree at
                        # most (m-1)/2-n-4; all other points have the version without 4.
                        for size, copies, offset in offsets:
                            for leaf in [False, True] if size > 1 else [False]:
                                axes = sum(
                                    (((1 << size) - 2) if leaf else 1)
                                    << (offset + i * size)
                                    for i in range(copies)
                                )
                                bound = (m - 1) // 2 - n - 4 * int(leaf)
                                extra.append(
                                    master.addConstr(
                                        gp.quicksum(
                                            (s & axes).bit_count() * v
                                            for s, v in active_pop.items()
                                        )
                                        <= axes.bit_count() * bound
                                    )
                                )
                        master.optimize()
                        record["closure_and_degrees"] = master.Status
                    master.remove(extra)
                    master.remove(pop)
                print(json.dumps(record), file=output, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, choices=range(15, 19))
    parser.add_argument("m", type=int)
    parser.add_argument("j", type=int)
    parser.add_argument("--index", type=int, nargs="+")
    parser.add_argument("--seconds", type=float, default=5)
    parser.add_argument("--four-count", type=int, choices=range(23, 33))
    a = parser.parse_args()
    if a.four_count is not None and (a.n, a.m, a.j) != (15, 151, 0):
        parser.error("the four-set count split is implemented for (15,151,0)")
    if a.m % 2 != 1 or not 135 <= a.m <= 155 or not 0 <= a.j <= a.n // 3:
        parser.error("use an odd size in 135..155 and a possible disjoint triple count")
    solve(a.n, a.m, a.j, a.index, a.seconds, sys.stdout, a.four_count)
