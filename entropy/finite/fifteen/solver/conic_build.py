"""Export the normalized fifteen-point rank relaxation with native PSD and EXP cones."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from functools import reduce
import gzip
import json
import importlib.util
from math import gcd, log, sqrt
from pathlib import Path


HERE = Path(__file__).resolve().parent
FIFTEEN = HERE.parent
spec = importlib.util.spec_from_file_location("conic_anchors", FIFTEEN / "anchor-cases/check.py")
anchors = importlib.util.module_from_spec(spec)
spec.loader.exec_module(anchors)
extension, rank = anchors.extension, anchors.rank
integer = anchors.load_module("conic_integer", FIFTEEN / "integer-ranks/check.py")
N, M, L = 15, 151, 134
RANKS = range(3, 14)


def tagged_rows(lo, hi, fixed, marked=None, parts=()):
    rows = extension.model(N, M, 0, ())
    anchors.extra_rows(rows, 4, lo, hi)
    rows.add([(rank.S(a), 15 - a) for a in RANKS], "stars", bb=15)
    yield from rows.items()
    if parts:
        from conic_orbits import orbit_rows
        yield from orbit_rows(parts, rank, extension.union_sizes)
    normals = json.loads((FIFTEEN / "anchor-cases/trace-normals.json").read_text())
    for a in (4, 5):
        for e in range(1, 16 - a):
            for normal in normals[f"{a}-{max(0, 4-e)}"]:
                tag = ("fibre", a, e, *normal)
                yield tag, anchors.fibre_row(4, tag)
    with gzip.open(FIFTEEN / "integer-ranks/certificates.json.gz", "rt") as stream:
        tags = {tuple(t) for data in json.load(stream) for t in data[2] if t[0] == "int"}
    case = integer.Case(M, 0)
    for tag in sorted(tags):
        yield tag, case.inequality(tag)
    for a, count in sorted(fixed.items()):
        yield ("fixed", a, 1), ([(rank.F(a), 1)], count)
        yield ("fixed", a, -1), ([(rank.F(a), -1)], -count)
        for b in RANKS:
            terms = [(rank.k(a, b, u), 1) for u in extension.union_sizes(N, a, b)]
            terms.append((rank.F(b), -count))
            for sign in (1, -1):
                yield ("fixed-y", a, b, sign), ([(key, sign * c) for key, c in terms], 0)
        for b in range(3, 16):
            terms = [(rank.W(a, b, u), 1) for u in extension.union_sizes(N, a, b)]
            terms.append((rank.S(b), -count))
            for sign in (1, -1):
                yield ("fixed-w", a, b, sign), ([(key, sign * c) for key, c in terms], 0)
    for b, count in sorted((marked or {}).items()):
        for sign in (1, -1):
            yield ("marked", b, sign), ([(rank.S(b), sign)], sign * count)
        for a in RANKS:
            terms = [(rank.W(a, b, u), 1) for u in extension.union_sizes(N, a, b)]
            terms.append((rank.F(a), -count))
            for sign in (1, -1):
                yield ("marked-w", a, b, sign), ([(key, sign * c) for key, c in terms], 0)



def simplify(source):
    """Eliminate forced zeros and duplicate/paired linear rows before CBF export."""
    rows = []
    for terms, rhs in source:
        co = Counter()
        for key, value in terms:
            co[key] += value
        rows.append(({k: c for k, c in co.items() if c}, rhs))
    zeros = set()
    while True:
        new = set()
        for co, rhs in rows:
            if rhs == 0 and all(value > 0 for value in co.values()):
                new.update(co)
        if not new:
            break
        zeros.update(new)
        rows = [({k: c for k, c in co.items() if k not in new}, rhs) for co, rhs in rows]

    keys = sorted({k for co, _ in rows for k in co}, key=str)
    index = {k: i for i, k in enumerate(keys)}
    ranges = {}
    for co, rhs in rows:
        if not co:
            if rhs < 0:
                raise ValueError("integer presolve contradiction")
            continue
        coeffs = sorted((index[k], c) for k, c in co.items())
        divisor = reduce(gcd, (abs(c) for _, c in coeffs))
        sign = 1 if coeffs[0][1] > 0 else -1
        tag = tuple((i, c // (sign * divisor)) for i, c in coeffs)
        val = Fraction(sign * rhs, divisor)
        low, high = ranges.get(tag, (None, None))
        if sign == 1:
            high = val if high is None else min(high, val)
        else:
            low = val if low is None else max(low, val)
        ranges[tag] = low, high
    return index, ranges, zeros


def sparse_expr(x, index, terms):
    import mosek.fusion as mf

    c = Counter()
    for key, value in terms:
        if key in index:
            c[index[key]] += value
    pairs = [(i, float(v)) for i, v in c.items() if v]
    if not pairs:
        return mf.Expr.constTerm(0.0)
    return mf.Expr.dot([v for _, v in pairs], x.pick([i for i, _ in pairs]))


def export(path, lo, hi, fixed, objective=None, marked=None, parts=()):
    if not 23 <= lo <= hi <= 32:
        raise ValueError("four-set count outside 23..32")
    if any(a not in RANKS or not 0 <= value <= L for a, value in fixed.items()):
        raise ValueError("invalid fixed residual rank or count")
    if any(b not in range(3, 16) or not 0 <= value <= 16 for b, value in (marked or {}).items()):
        raise ValueError("invalid fixed marked rank or count")
    if parts:
        from conic_orbits import marked_counts
        required = marked_counts(parts)
        if any(required[b] != value for b, value in (marked or {}).items()):
            raise ValueError("inconsistent marked degree profile")
        marked = required
    if objective is not None and (objective[0] not in RANKS or objective[1] not in (1,-1)):
        raise ValueError("invalid linear rank objective")
    if lo == hi:
        # At m=151 the omission-capacity row forces S(4)=0.
        if fixed.get(4, lo) != lo:
            raise ValueError("inconsistent fixed rank four")
        fixed = {**fixed, 4: lo}
    linear_rows = (value for _, value in tagged_rows(lo, hi, fixed, marked, parts))
    build = write_conic_model(path, N, M, linear_rows, objective=objective, name="frankl151")
    return {"members": M, "four_sets": [lo, hi], "fixed_residual": fixed, "fixed_marked": marked or {},
            "star_orbits": list(parts), **build}


def marked_basis(n, ell, mark_masks):
    """Select independent marked vectors from their known integer Gram matrix."""
    layers = defaultdict(list)
    for mask in mark_masks:
        b = mask.bit_count()
        if ell <= b <= n-ell:
            layers[b].append(mask)
    ranks = sorted(layers)
    products = {(b, c): sum(rank.gram(n, b, c, (s | t).bit_count(), ell)
                           for s in layers[b] for t in layers[c])
                for b in ranks for c in ranks}
    return independent_layers(ranks, products), products


def independent_layers(ranks, products):
    """Select a nonsingular principal submatrix of a positive-semidefinite matrix."""
    reduced = {key: Fraction(val) for key, val in products.items()}
    active = []
    for i, b in enumerate(ranks):
        pivot = reduced[b, b]
        if pivot < 0:
            raise ValueError("indefinite marked Gram matrix")
        if not pivot:
            continue
        active.append(b)
        for c in ranks[i+1:]:
            for d in ranks[i+1:]:
                reduced[c, d] -= reduced[c, b] * reduced[b, d] / pivot
    return active


def mixture_layers(n, ell, mixture):
    """Gram layers of marked vectors whose full pair counts depend on the selected order."""
    known = [(selector, marked_basis(n, ell, masks)[1]) for selector, masks in mixture]
    ranks = sorted({b for _, products in known for b, _ in products})
    totals = {(b, c): sum(v.get((b, c), 0) for _, v in known) for b in ranks for c in ranks}
    return independent_layers(ranks, totals), known


def write_conic_model(path, N, M, linear_rows, *, objective=None, name="frankl", mark_masks=(), scalar_psd=False, mark_mixture=(), mark_moments=None, extra_gram=None,
                      resolved_outputs=None, entropy_penalty=(), empty_weight=0):
    """Export rank-pair entropy and every harmonic Gram block on the selected ground."""
    import mosek.fusion as mf

    if sum((bool(mark_mixture), bool(mark_masks), mark_moments is not None)) > 1:
        raise ValueError("Choose one representation of the marked Gram matrix")
    if type(empty_weight) is not int or empty_weight < 0:
        raise ValueError("The additional empty-set weight must be a nonnegative integer")
    if empty_weight and M % 2 != 1:
        raise ValueError("The weighted entropy bound assumes an odd minimum family size")
    L = M - N - 2
    ranks_in_model = range(3, N - 1)
    if resolved_outputs is None:
        resolved_outputs = {}
    index, rows, zeros = simplify(linear_rows)
    with mf.Model(name) as model:
        x = model.variable("counts", len(index), mf.Domain.greaterThan(0.0))
        groups = defaultdict(list)
        for co, (lb, ub) in rows.items():
            if lb == ub:
                groups["eq"].append((co, lb))
            else:
                if lb is not None:
                    groups["lb"].append((co, lb))
                if ub is not None:
                    groups["ub"].append((co, ub))
        for tag, records in groups.items():
            ii, jj, vv, rhs = [], [], [], []
            for i, (co, bound) in enumerate(records):
                scale = max(abs(c) for _, c in co)
                for j, c in co:
                    ii.append(i)
                    jj.append(j)
                    vv.append(c / scale)
                rhs.append(float(bound / scale))
            matrix = mf.Matrix.sparse(len(records), len(index), ii, jj, vv)
            domain = {"eq": mf.Domain.equalsTo, "lb": mf.Domain.greaterThan,
                      "ub": mf.Domain.lessThan}[tag]
            model.constraint(mf.Expr.mul(matrix, x), domain(rhs))

        dimensions = []
        for ell in range(N // 2 + 1):
            ranks = [a for a in ranks_in_model if ell <= a <= N - ell and rank.F(a) not in zeros]
            if mark_moments is not None:
                marked_ranks, variable_products = mark_moments(ell)
            elif mark_mixture:
                marked_ranks, variable_products = mixture_layers(N, ell, mark_mixture)
            else:
                marked_ranks, known_products = marked_basis(N, ell, mark_masks)
            dimension = len(ranks) + len(marked_ranks)
            dimensions.append(dimension)
            if dimension == 0:
                continue
            if scalar_psd and dimension == 1:
                block = model.variable(f"G{ell}", [1, 1], mf.Domain.greaterThan(0.0))
            else:
                block = model.variable(f"G{ell}", mf.Domain.inPSDCone(dimension))
            scales = {a: sqrt(rank.gram(N, a, a, a, ell)) for a in ranks}
            for i, a in enumerate(ranks):
                for j, b in enumerate(ranks[:i+1]):
                    terms = [(rank.k(a, b, u), rank.gram(N, a, b, u, ell) /
                              (scales[a] * scales[b] * L))
                             for u in extension.union_sizes(N, a, b)]
                    model.constraint(mf.Expr.sub(block.index(i, j),
                                                 sparse_expr(x, index, terms)),
                                     mf.Domain.equalsTo(0.0))

            # Append independent vectors for the marked ranks. Their mutual inner
            # products are constants, and the cross terms count actual partners W.
            for i, b in enumerate(marked_ranks, start=len(ranks)):
                norm = sqrt(rank.gram(N, b, b, b, ell))
                for j, a in enumerate(ranks):
                    terms = [(rank.W(a, b, u), rank.gram(N, a, b, u, ell) / (norm * scales[a] * L))
                             for u in extension.union_sizes(N, a, b)]
                    model.constraint(mf.Expr.sub(block.index(i, j), sparse_expr(x, index, terms)),
                                     mf.Domain.equalsTo(0.0))
                for j, c in enumerate(marked_ranks[:i-len(ranks)+1], start=len(ranks)):
                    other = sqrt(rank.gram(N, c, c, c, ell))
                    if mark_mixture or mark_moments is not None:
                        # Each supplied linear form equals the marked inner product
                        # on an actual family, using selectors or product moments.
                        terms = [(selector, products.get((b, c), 0) / (L * norm * other))
                                 for selector, products in variable_products]
                        entry = mf.Expr.sub(block.index(i, j), sparse_expr(x, index, terms))
                        model.constraint(entry, mf.Domain.equalsTo(0.0))
                    else:
                        inner = known_products[b, c]
                        model.constraint(block.index(i, j), mf.Domain.equalsTo(inner / (L * norm * other)))
            if extra_gram is not None:
                extra_gram(model, x, index, ell, ranks, block)
        # The first two EXP coordinates are N_u/L and Y_u/L^2, respectively.
        # The third is -t_u, giving t_u >= (Y_u/L^2) log((Y_u/L^2)/(N_u/L)).
        # An identically zero numerator contributes zero to relative entropy.
        exps = []
        for u in range(3, N + 1):
            if u in resolved_outputs:
                continue
            numerator = [(rank.k(a, b, u), 1 / L**2) for a in ranks_in_model for b in ranks_in_model
                         if u in extension.union_sizes(N, a, b)]
            if empty_weight and u in ranks_in_model:
                numerator.append((rank.F(u), 2 * empty_weight / L**2))
            if not any(key in index for key, _ in numerator):
                continue
            denominator = [(rank.S(u), 1 / L)]
            if u in ranks_in_model:
                denominator.append((rank.F(u), 1 / L))
            z = model.variable(f"epigraph{u}", 1, mf.Domain.unbounded())
            model.constraint(mf.Expr.vstack(sparse_expr(x, index, denominator),
                                            sparse_expr(x, index, numerator), mf.Expr.neg(z)),
                             mf.Domain.inPExpCone())
            exps.append(z)
        bound = extension.entropy_rhs(N, L) / (rank.LOG * L**2) + 1 - log(L)
        if empty_weight:
            c = empty_weight
            total_weight = L + c
            q = L - ((M - 1) // 2 - N)
            input_weight_entropy = total_weight * log(total_weight) - c * log(c)
            # Original split histories still give their forced-absence correction.
            # Only the scalar chain-rule baseline and the pair mass change here.
            added_lower = 1.6180339 * ((q + c) * input_weight_entropy - q * L * log(L))
            bound += (2 * total_weight**2 * log(total_weight) - 2 * L**2 * log(L)
                      - 2 * c * L * log(L) - c**2 * log(c**2) - added_lower) / L**2
        total = mf.Expr.add(exps)
        if resolved_outputs or entropy_penalty:
            # A cell with c outputs and exactly w ordered preimages per output
            # contributes c*w*log(w/L)/L^2 to the normalized entropy loss.
            terms = []
            for cells in resolved_outputs.values():
                for key, original in cells:
                    # Every resolved cell represents residual members.
                    w = original + 2 * empty_weight
                    if w:
                        terms.append((key, w * log(w/L) / L**2))
            terms.extend(entropy_penalty)
            total = mf.Expr.add(total, sparse_expr(x, index, terms))
        model.constraint(total, mf.Domain.lessThan(bound))
        if objective is not None:
            a, sign = objective
            model.objective(mf.ObjectiveSense.Minimize, sparse_expr(x, index, [(rank.F(a), sign)]))
        model.writeTask(str(path))
    return {"linear_count_variables": len(index), "zero_variables_removed": len(zeros),
            "linear_rows": sum(map(len, groups.values())), "psd_dimensions": dimensions,
            "exponential_cones": len(exps), "objective": objective}



if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("output", type=Path)
    ap.add_argument("lo", type=int)
    ap.add_argument("hi", type=int)
    ap.add_argument("--fix", nargs=2, type=int, action="append", default=[])
    ap.add_argument("--fix-mark", nargs=2, type=int, action="append", default=[])
    ap.add_argument("--parts", nargs="+", type=int, default=[])
    ap.add_argument("--objective", nargs=2, type=int, metavar=("RANK", "SIGN"))
    args = ap.parse_args()
    print(json.dumps(export(args.output, args.lo, args.hi, dict(args.fix), args.objective, dict(args.fix_mark), args.parts)))
