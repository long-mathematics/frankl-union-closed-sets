"""Certify the triple-free, all-coatom case at 139 members on 16 and 17 points.

Run python3 check.py to verify both archives with the standard library. Use
--points 16 or --points 17 for one archive. With Gurobi and NumPy, for example,
OPENBLAS_NUM_THREADS=1 python3 check.py --discover 139 --points 16 --output fresh.json.gz
regenerates a ray. Discovery on 17 points uses the archived integer Gram directions
unless an explicit list is given with --directions.

Choose a counterexample minimizing (number of members, number of distinct
nonzero columns). Remove the empty set, top and n coatoms. The L=m-n-2
residual sets have rank 4..n-2 and degree at most k=(m-1)/2-n. A point t of
maximum frequency occurs exactly k times. Type (i,a) denotes t-membership
i and full rank a. Thus the two input layer sizes are L-k and k. A typed
pair variable counts ordered pairs from its two specified types, and c is
the rank of their union on the other n-1 points. Symmetry permits storing
one type order. The diagonal whose union has the input rank equals the
number of sets of that type.

Match row sums and project pairs to the old rank variables. Count choices
in a fixed union or at a fixed input to bound each pair multiplicity.
On the exterior coordinates each point has degree at most k. Two residual
pairs differing only at t are guaranteed by minimality. Marked pairs are
determined by the n coatoms and top.

For each degree, rank.gram on the exterior coordinates is a positive
multiple of the inner product of the exterior subset vectors in rank.tex
(under entropy/finite/rank-entropy). Sum these vectors with independent
coefficients for each type. The squared norm is nonnegative, even when
the two t-layers contain equal exterior subsets. In degree zero the full
matrix of type-pair sums equals the population vector times its transpose.
Augmenting it with that vector and a bottom-right one preserves positivity.
Each integer direction gives a linear inequality. The certificates combine
these inequalities with the archived rank model. Bounding each variable block's
total mass controls the effect of rounding the dual prices to integers.

For the optional numerical conic experiments run one of the following with
MOSEK Fusion installed, then pass the CBF to conic_solve.py in
entropy/finite/fifteen/solver. The two solvers' statuses and hashes are in
native-runs.json. The 16-point, 149-member full-PSD model has a numerical
feasible status from MOSEK. The reduced 17-point, 139-member native model
returned infeasible with both solvers; its rounded dual Gram eigenvectors
supplied the directions for the independent 17-point integer certificate.

    python3 check.py --cbf149 pilot149.cbf
    python3 check.py --points 17 --members 139 --cbf pilot17.cbf
    python3 check.py --points 17 --members 139 --cbf pilot17-reduced.cbf --reduce
"""

import argparse
from collections import Counter, defaultdict
from contextlib import nullcontext
import gzip
import json
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb, sqrt
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "rank-extension"))
from check import inequality, model, rank


def archived_directions(n):
    with gzip.open(HERE.parents[1] / "rank-extension/certificates.json.gz", "rt") as f:
        data = json.load(f)
    return sorted(
        {
            tuple(tag)
            for key, terms in data.items()
            if key.startswith(f"{n}-")
            for tag, _ in terms
            if tag[0] in ("en", "gram")
        }
    )


class Relaxation:
    def __init__(self, lp, n):
        self.lp = lp
        self.n = n
        self.variables = {}
        self.records = []

    def le(self, terms, rhs=0):
        coeff = Counter()
        for key, number in terms:
            coeff[key] += number
        coeff = {key: value for key, value in coeff.items() if value}
        if not coeff and rhs >= 0:
            return
        scale = max(map(abs, coeff.values()), default=1)
        if self.lp is None:
            self.records.append((coeff, rhs, scale, None))
            return
        import gurobipy as gp

        for key in coeff:
            if key not in self.variables:
                self.variables[key] = self.lp.addVar()
        expr = gp.LinExpr([v / scale for v in coeff.values()], [self.variables[k] for k in coeff])
        row = self.lp.addConstr(expr <= rhs / scale)
        self.records.append((coeff, rhs, scale, row))

    def eq(self, terms, rhs=0):
        self.le(terms, rhs)
        self.le([(k, -v) for k, v in terms], -rhs)

    def margin(self, L, prices):
        combined = Counter()
        rhs = 0
        for idx, w in prices:
            if (
                type(idx) is not int
                or not 0 <= idx < len(self.records)
                or type(w) is not int
                or w <= 0
            ):
                raise ValueError("invalid row index or nonnegative price")
            co, b, _, _ = self.records[idx]
            rhs += w * b
            for key, c in co.items():
                combined[key] += w * c
        # Old triangular pair counts, and the new counts including their
        # diagonals, each have mass at most L^2. Duplicate orders are omitted.
        mass = {"original": L**2, "split": L**2, "w": (self.n + 1) * L, "S": self.n + 1, "cube": L}
        minima = dict.fromkeys(mass, 0)
        for key, c in combined.items():
            group = "original" if isinstance(key[0], int) else key[0]
            minima[group] = min(minima[group], c)
        return sum(mass[b] * minima[b] for b in mass) - rhs

    def check_ray(self, L, initial, directions, output, m):
        ray = [
            (idx, Fraction(row.FarkasDual) / scale)
            for idx, (_co, _b, scale, row) in enumerate(self.records)
            if row.FarkasDual > 0
        ]
        top = max(w for _, w in ray)
        for digits in (35, 65, 100):
            prices = [(idx, round(10**digits * w / top)) for idx, w in ray]
            prices = [(idx, w) for idx, w in prices if w]
            gap = self.margin(L, prices)
            if gap > 0:
                print(
                    f"EXACT contradiction using {len(prices)} integer prices, margin {gap}",
                    flush=True,
                )
                if output:
                    proof = {
                        "m": m,
                        "n": self.n,
                        "initial_rows": initial,
                        "rows": [[idx, w] for idx, w in prices if idx < initial],
                        "gram": [
                            [*directions[idx - initial], w] for idx, w in prices if idx >= initial
                        ],
                    }
                    output.write_bytes(
                        gzip.compress(json.dumps(proof, separators=(",", ":")).encode(), mtime=0)
                    )
                return True
        print("Numerical infeasibility only: exact ray check failed", flush=True)
        return False


def append_gram(r, kernel, prices):
    scale, entries = kernel
    if len(prices) != len(scale) or not all(type(v) is int for v in prices):
        raise ValueError("invalid integer Gram direction")
    coeff = Counter()
    for i, j, terms in entries:
        w = (1 + int(i != j)) * prices[i] * prices[j]
        for key, c in terms:
            coeff[key] -= w * c
    r.le([(key, c) for key, c in coeff.items() if key is not None], -coeff[None])


def solve(m, rounds, proof=None, output=None, export=None, n=16, seeds=(), reduced=False):
    d = n - 1
    L = m - n - 2
    k = m // 2 - n
    sizes = (L - k, k)
    types = [(i, a) for i in (0, 1) for a in range(4, d)]
    pop = {t: ("split", *t) for t in types}
    marks = {(0, d): 1, (1, d): d, (1, n): 1}
    numerical = proof is None and export is None
    if numerical:
        import gurobipy as gp
        import numpy as np
    with gp.Env(empty=True) if numerical else nullcontext() as env:
        if numerical:
            env.setParam("OutputFlag", 0)
            env.start()
        with gp.Model(env=env) if numerical else nullcontext() as lp:
            if numerical:
                lp.Params.Threads = 1
                lp.Params.Method = 1
                lp.Params.DualReductions = 0
                lp.Params.InfUnbdInfo = 1
                lp.Params.TimeLimit = 30
            r = Relaxation(lp, n)
            old = model(n, m, 0, ())
            for tag in list(old) + archived_directions(n):
                r.le(*inequality(n, old, tag, L))
            for a in range(3, n + 1):
                r.eq([(rank.S(a), 1)], n if a == d else int(a == n))
            for a in range(3, d):
                r.eq([(rank.W(a, d, d), 1), (rank.F(a), a - n)])
                r.eq([(rank.W(a, d, n), 1), (rank.F(a), -a)])
            for a in range(4, d):
                r.eq([(rank.F(a), 1), (pop[0, a], -1), (pop[1, a], -1)])
            for i in (0, 1):
                r.eq([(pop[t], 1) for t in types if t[0] == i], sizes[i])
            for (i, a), f in pop.items():
                r.le([(f, 1)], comb(d, a - i))

            old_y, row = defaultdict(list), defaultdict(list)
            inside, outside = defaultdict(list), defaultdict(list)
            edges, cells = [], {}
            for t, v in combinations_with_replacement(types, 2):
                (i, a), (j, b) = t, v
                x, y = a - i, b - j
                l = i | j
                for c in range(max(x, y), min(d, x + y) + 1):
                    u, h = c + l, x + y - c
                    z = pop[t] if t == v and u == a else ("split", *t, *v, c)
                    cells[t, v, c] = z
                    old_y[rank.k(a, b, u)].append((z, 1 + int(t != v and a == b)))
                    row[t, j].append((z, 1))
                    inside[t].append((z, h))
                    outside[t].append((z, y - h))
                    if t != v:
                        row[v, i].append((z, 1))
                        inside[v].append((z, h))
                        outside[v].append((z, x - h))
                    # A union of exterior rank c permits C(c,x) C(x,h)
                    # exterior input pairs. Bound also from either fixed input.
                    bound = comb(c, x) * comb(x, h)
                    output_terms = [(pop[l, u], -bound)] if (l, u) in pop else []
                    r.le([(z, 1)] + output_terms, bound * marks.get((l, u), 0))
                    r.le([(z, 1), (pop[t], -comb(d - x, y - h) * comb(x, h))])
                    r.le([(z, 1), (pop[v], -comb(d - y, x - h) * comb(y, h))])
                    if i == 0 and j == 1 and x == y == c:
                        edges.append((z, -1))
            for key, terms in old_y.items():
                r.eq(terms + [(key, -1)])
            for t in types:
                i, a = t
                for j in (0, 1):
                    r.eq(row[t, j] + [(pop[t], -sizes[j])])
                r.le(inside[t] + [(pop[t], -k * (a - i))])
                r.le(outside[t] + [(pop[t], -k * (d - a + i))])
            r.le(edges, -2)

            kernels = []
            for degree in range(d // 2 + 1):
                block = [t for t in types if degree <= min(t[1] - t[0], d - t[1] + t[0])]
                scale = (
                    [1] * len(block)
                    if proof is not None
                    else [sqrt(rank.gram(d, a - i, a - i, a - i, degree)) for i, a in block]
                )
                entries = []
                for i, t in enumerate(block):
                    for j in range(i, len(block)):
                        v = block[j]
                        x, y = t[1] - t[0], v[1] - v[0]
                        terms = [
                            (cells[t, v, c], rank.gram(d, x, y, c, degree))
                            for c in range(max(x, y), min(d, x + y) + 1)
                        ]
                        entries.append((i, j, terms))
                # In degree zero the exact pair matrix equals pop*pop^T.
                # The extra row with entries pop and bottom-right 1 is valid.
                if degree == 0:
                    p = len(block)
                    entries += [(i, p, [(pop[t], 1)]) for i, t in enumerate(block)]
                    entries.append((p, p, [(None, 1)]))
                    scale.append(1.0)
                kernels.append((scale, entries))

            initial = len(r.records)
            directions = []
            if proof is not None:
                if proof.get("n", 16) != n or proof["m"] != m or proof["initial_rows"] != initial:
                    raise ValueError("archive parameters differ")
                prices = list(proof["rows"])
                if any(not 0 <= key < initial for key, _ in prices):
                    raise ValueError("invalid initial row index")
                for degree, vector, price in proof["gram"]:
                    if type(degree) is not int or not 0 <= degree < len(kernels):
                        raise ValueError("invalid Gram degree")
                    key = len(r.records)
                    append_gram(r, kernels[degree], vector)
                    if len(r.records) != key + 1:
                        raise ValueError("empty Gram row")
                    prices.append((key, price))
                gap = r.margin(L, prices)
                if gap <= 0:
                    raise ValueError("nonpositive contradiction margin")
                print(
                    f"n={n}, m={m}: {len(prices)} integer prices, including {len(proof['gram'])} "
                    f"polarized Gram rows: exact positive margin {gap}"
                )
                return True
            if export is not None:
                if reduced:
                    eliminate_aggregates(r, n, old_y, kernels, types)
                export(r, kernels, L)
                return True
            for degree, vector in seeds:
                if type(degree) is not int or not 0 <= degree < len(kernels):
                    raise ValueError("invalid seed degree")
                before = len(r.records)
                append_gram(r, kernels[degree], vector)
                if len(r.records) > before:
                    directions.append((degree, vector))
            for step in range(rounds + 1):
                lp.optimize()
                print(f"m={m} round={step} rows={lp.NumConstrs} status={lp.Status}", flush=True)
                if lp.Status == gp.GRB.INFEASIBLE:
                    return r.check_ray(L, initial, directions, output, m)
                if lp.Status != gp.GRB.OPTIMAL or step == rounds:
                    return False
                values = {key: var.X for key, var in r.variables.items()}
                values[None] = 1
                added = 0
                for degree, (scale, entries) in enumerate(kernels):
                    mat = np.zeros((len(scale), len(scale)))
                    for i, j, terms in entries:
                        value = sum(c * values[key] for key, c in terms) / (scale[i] * scale[j])
                        mat[i, j] = mat[j, i] = value
                    eig, basis = np.linalg.eigh(mat)
                    for col, value in enumerate(eig):
                        if value >= -1e-6:
                            break
                        prices = [
                            round(10**10 * float(w) / s) for w, s in zip(basis[:, col], scale)
                        ]
                        before = len(r.records)
                        append_gram(r, kernels[degree], prices)
                        if len(r.records) == before:
                            continue
                        directions.append((degree, prices))
                        added += 1
                if added == 0:
                    print("Projected point meets the Gram tests to tolerance.", flush=True)
                    return False


def eliminate_aggregates(r, n, old_y, kernels, types):
    # Substitute exact coatom/aggregate pair counts before numerical presolve.
    d = n - 1
    rows = []
    for coeff, rhs, _scale, _row in r.records:
        new = Counter()
        for key, z in coeff.items():
            block = key[0]
            if block == "split":
                new[key] += z
            elif isinstance(block, int):
                for k, c in old_y[key]:
                    new[k] += z * c
            elif block == "S":
                rhs -= (n if key[1] == d else int(key[1] == n)) * z
            elif block == "w":
                _, a, j, u = key
                mult = (n - a if u == d else a) if j == d else int(j == n)
                for k, c in old_y[rank.F(a)]:
                    new[k] += z * mult * c
            elif block != "cube":
                raise ValueError("unexpected count variable")
        rows.append((new, rhs, 0, None))
    r.records = rows
    # Every degree-zero row satisfies sum over layer i = L_i times its
    # last coordinate. This also holds for the augmented last row. Drop one
    # type from each layer; its row/column is a linear combination of the rest.
    scale, entries = kernels[0]
    omitted = {len(types) // 2 - 1, len(types) - 1}
    index = {i: j for j, i in enumerate(i for i in range(len(scale)) if i not in omitted)}
    kernels[0] = (
        [v for i, v in enumerate(scale) if i not in omitted],
        [
            (index[i], index[j], terms)
            for i, j, terms in entries
            if i not in omitted and j not in omitted
        ],
    )


def write_native_cbf(r, kernels, L, path):
    import importlib.util
    import mosek.fusion as mf

    # Reuse the existing exact zero/duplicate elimination and Fusion adapter.
    module_path = HERE.parents[1] / "fifteen/solver/conic_build.py"
    spec = importlib.util.spec_from_file_location("native_presolve", module_path)
    op = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(op)
    index, rows, _ = op.simplify((co.items(), b) for co, b, _, _ in r.records)
    with mf.Model("polarized") as M:
        x = M.variable("counts", len(index), mf.Domain.greaterThan(0.0))
        groups = defaultdict(list)
        for co, (lo, hi) in rows.items():
            if lo == hi:
                groups["eq"].append((co, lo))
            else:
                if lo is not None:
                    groups["lo"].append((co, lo))
                if hi is not None:
                    groups["hi"].append((co, hi))
        for tag, rs in groups.items():
            ii, jj, vv, rhs = [], [], [], []
            for i, (co, b) in enumerate(rs):
                scale = max(abs(c) for _, c in co)
                for j, c in co:
                    ii.append(i)
                    jj.append(j)
                    vv.append(c / scale)
                rhs.append(float(b / scale))
            A = mf.Matrix.sparse(len(rhs), len(index), ii, jj, vv)
            domain = {
                "eq": mf.Domain.equalsTo,
                "hi": mf.Domain.lessThan,
                "lo": mf.Domain.greaterThan,
            }[tag]
            M.constraint(mf.Expr.mul(A, x), domain(rhs))
        for degree, (scale, entries) in enumerate(kernels):
            b = M.variable("G" + str(degree), mf.Domain.inPSDCone(len(scale)))
            for i, j, terms in entries:
                normal = (
                    scale[i] * scale[j] * L
                    if degree
                    else (L if i < len(scale) - 1 else 1) * (L if j < len(scale) - 1 else 1)
                )
                expr = op.sparse_expr(
                    x, index, [(key, w / normal) for key, w in terms if key is not None]
                )
                const = sum(w / normal for key, w in terms if key is None)
                M.constraint(mf.Expr.sub(b.index(i, j), expr), mf.Domain.equalsTo(const))
        M.writeTask(str(path))
        print(
            "sizes",
            len(index),
            sum(map(len, groups.values())),
            [len(scale) for scale, _ in kernels],
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--discover",
        type=int,
        choices=range(139, 150, 2),
        metavar="ODD_SIZE",
        help="search with one Gurobi thread and NumPy",
    )
    p.add_argument("--rounds", type=int, default=14)
    p.add_argument("--output", type=Path, help="write a new verified certificate in discovery mode")
    p.add_argument(
        "--cbf149",
        "--cbf",
        type=Path,
        metavar="FILE",
        help="export the full-PSD pilot (MOSEK Fusion, default size 149)",
    )
    p.add_argument(
        "--members",
        type=int,
        choices=range(139, 150, 2),
        default=149,
        help="member count for the optional native CBF export",
    )
    p.add_argument("--points", type=int, choices=(16, 17))
    p.add_argument(
        "--reduce",
        action="store_true",
        help="eliminate aggregate variables and the two forced degree-zero null directions in the optional CBF",
    )
    p.add_argument(
        "--directions",
        type=Path,
        help="optional JSON list of integer Gram directions for discovery",
    )
    args = p.parse_args()
    if args.reduce and not args.cbf149:
        p.error("--reduce requires --cbf")
    n = args.points or 16
    if args.cbf149:
        if args.discover or args.output:
            p.error("--cbf selects a separate export")
        success = solve(
            args.members,
            0,
            export=lambda r, k, l: write_native_cbf(r, k, l, args.cbf149),
            n=n,
            reduced=args.reduce,
        )
    elif args.discover is None:
        if args.output or args.directions:
            p.error("--output and --directions require --discover")
        for n in (args.points,) if args.points else (16, 17):
            archive = "139.json.gz" if n == 16 else "17-139.json.gz"
            proof = json.loads(gzip.decompress((HERE / archive).read_bytes()))
            solve(139, 0, proof=proof, n=n)
        success = True
    else:
        if args.directions:
            seeds = json.loads(args.directions.read_text())
        elif n == 17 and args.discover == 139:
            archive = json.loads(gzip.decompress((HERE / "17-139.json.gz").read_bytes()))
            seeds = [(ell, v) for ell, v, _w in archive["gram"]]
        else:
            seeds = ()
        success = solve(args.discover, args.rounds, output=args.output, n=n, seeds=seeds)
    raise SystemExit(0 if success else 1)
