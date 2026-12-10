"""Rank inequalities from promoting leaves outside a selected member."""

from math import comb
from pathlib import Path
import sys

FRONTIER = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(FRONTIER / "marked"))
from star_orders import partitions, profiles, center_mask


def equal(terms, rhs=0):
    yield terms, rhs
    yield [(key, -c) for key, c in terms], -rhs


def pair(rank, n, a, b, u, c):
    """Full-family partners of a residual anchor; the empty partner is separate."""
    if b == 0:
        return [(rank.F(a), c)] if a == u else []
    if b < 3 or b > n:
        return []
    terms = [(rank.W(a, b, u), c)]
    if b <= n - 2:
        terms.append((rank.k(a, b, u), c))
    return terms


def disjoint_cap(n, m, a, k, h=0):
    """Largest integer d allowed by the marked-row incidence and cube bounds."""
    t = (m - 1) // 2
    allowance = a * t - m - a * (a - 2) - 4 * h
    # At most 2^(n-a-k) exterior subsets, and at most t rows containing A.
    ceiling = min((1 << (n - a - k)), t // (1 << k))
    for d in range(ceiling, 0, -1):
        marked_cores = max(0, n - a - k + 1 - d)
        if (a - 1) * ((1 << k) * d + marked_cores) - d <= allowance:
            return d
    return 0


def rows(rank, caps, n, m, anchor_sizes):
    t = (m - 1) // 2
    for a in anchor_sizes:
        if not 3 <= a <= n - 2:
            raise ValueError("Anchor must be a possible residual rank")
        bounds = {k: disjoint_cap(n, m, a, k) for k in range(n - a + 1)}
        leaves = [k for k, bound in bounds.items() if bound]
        if not leaves:
            yield [(rank.F(a), 1)], 0
            continue
        populations = {k: ("leaf-anchor", a, k) for k in leaves}
        yield from equal([(p, 1) for p in populations.values()] + [(rank.F(a), -1)])
        mark_terms = [
            (rank.W(a, b, u), -(n - u))
            for b in range(3, n)
            for u in range(max(a, b + 1), min(a + b, n) + 1)
            if u < n
        ]
        yield from equal([(p, k) for k, p in populations.items()] + mark_terms)
        partners = {}
        for k, pop in populations.items():
            exterior = n - a - k
            partners[k, 0] = pop
            for b in range(3, exterior + 1):
                h = ("leaf-disjoint", a, k, b)
                partners[k, b] = h
                cap = (
                    min(comb(exterior, b), caps[b][exterior])
                    if b in caps
                    else comb(exterior, b)
                )
                yield [(h, 1), (pop, -cap)], 0
            # Every d0 is integral, including when the orbit weights are relaxed.
            max_disjoint = bounds[k]
            h_for_k = [(h, b) for (w, b), h in partners.items() if w == k]
            yield [(h, 1) for h, _ in h_for_k] + [(pop, -max_disjoint)], 0
            yield (
                [(h, (1 + (1 << k)) * b) for h, b in h_for_k if b]
                + [(pop, -exterior * t)],
                0,
            )
        for b in range(3, n - a + 1):
            yield from equal(
                [(h, 1) for (k, j), h in partners.items() if j == b]
                + pair(rank, n, a, b, a + b, -1)
            )
        for e in range(n - a + 1):
            forced = [
                (h, comb(k, e - b)) for (k, b), h in partners.items() if 0 <= e - b <= k
            ]
            yield forced + pair(rank, n, a, a + e, a + e, -1), 0


def order_stats(n, m):
    """Count four-set orbit types after the mark-at-least-eight and three-star tests."""
    total = kept = 0
    for parts in partitions(n, n - 3):
        if max(parts) > n - 8:
            continue
        for mask, _ in profiles(parts):
            if mask.bit_count() != 4 or (mask & center_mask(parts)).bit_count() < 3:
                continue
            offset = k = h = 0
            for size in parts:
                local = (mask >> offset) & ((1 << size) - 1)
                if local:
                    k += size - local.bit_count()
                    h += local.bit_count() - 1
                offset += size
            total += 1
            kept += bool(disjoint_cap(n, m, 4, k, h))
    return total, kept


def screen(n, m, triples):
    """Compare fractional F4 ranges before and after the rank-3 through rank-7 cuts."""
    from collections import Counter
    import gurobipy as gp
    from profiles import linear_directions, inequality, model, rank
    from check import caps

    source = model(n, m, triples, ())
    with gp.Env(empty=True) as env:
        env.setParam("OutputFlag", 0)
        env.start()
        with gp.Model(env=env) as lp:
            lp.Params.Threads = 1
            lp.Params.Method = 1
            lp.Params.DualReductions = 0
            variables = {}

            def add(terms, rhs):
                weights = Counter()
                for key, c in terms:
                    weights[key] += c
                active = [(key, c) for key, c in weights.items() if c]
                for key, _ in active:
                    if key not in variables:
                        variables[key] = lp.addVar()
                scale = max((abs(c) for _, c in active), default=1)
                expr = gp.LinExpr(
                    [c / scale for _, c in active],
                    [variables[key] for key, _ in active],
                )
                lp.addConstr(expr <= rhs / scale)

            def bounds():
                values = []
                for sense in (gp.GRB.MINIMIZE, gp.GRB.MAXIMIZE):
                    lp.setObjective(variables[rank.F(4)], sense)
                    lp.optimize()
                    if lp.Status != gp.GRB.OPTIMAL:
                        return str(lp.Status)
                    values.append(round(lp.ObjVal, 3))
                return values

            for tag in [*source, *linear_directions(n)]:
                add(*inequality(n, source, tag, m - n - 2))
            old = bounds()
            for terms, rhs in rows(rank, caps(n, triples), n, m, range(3, 8)):
                add(terms, rhs)
            return old, bounds()


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, choices=(16, 17))
    parser.add_argument("m", type=int, choices=(141, 147))
    parser.add_argument(
        "--screen",
        type=int,
        choices=range(6),
        metavar="J",
        help="also solve the rank LP for J triples with Gurobi",
    )
    args = parser.parse_args()
    total, kept = order_stats(args.n, args.m)
    print(f"Marked leaf-cube inequality keeps {kept} of {total} four-set orbit types.")
    if args.screen is not None:
        print(
            "Rank-LP minimum and maximum F4 before and after:",
            screen(args.n, args.m, args.screen),
        )
