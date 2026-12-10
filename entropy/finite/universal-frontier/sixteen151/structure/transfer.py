"""Verify fixed price lists at several odd sizes using rank and marked-row masses."""
import argparse
from collections import Counter
from functools import cache
import gzip
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
import json
from math import comb
from pathlib import Path

FRONTIER = Path(__file__).resolve().parents[2]


def load(name, path):
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


multiple = load("multiple_transfer", FRONTIER / "sixteen149/multiple/check.py")
partitions = load("tree_transfer", FRONTIER / "marked/tree_replay.py").partitions
fixed = multiple.fixed
rank = fixed.rank

# Each interval includes every odd size from 135 up to the listed endpoint.
# The separate 149 receipts demonstrate replay with one common source size.
# Columns give n, J, original member count, archive, last member count.
CASES = (
    (16, 2, 149, "sixteen149", 149), (16, 3, 149, "sixteen149", 155),
    (16, 4, 149, "sixteen149", 165), (16, 5, 149, "rank", 153),
    (16, 3, 147, "sixteen151", 157), (16, 4, 145, "sixteen151", 179),
    (17, 2, 139, "size139", 139), (17, 3, 139, "size139", 143),
    (17, 4, 139, "size139", 145), (17, 5, 137, "size137", 145),
    (18, 2, 139, "size139", 139), (18, 3, 139, "size139", 143),
    (18, 4, 137, "size137", 143), (18, 5, 137, "size137", 145),
    (18, 6, 137, "size137", 155),
)


@cache
def price_archive(source):
    path = {"sixteen149": "sixteen149/multiple/certificates.json.gz",
            "sixteen151": "sixteen151/multiple/certificates.json.gz",
            "size139": "size139/runs.json.gz", "size137": "size137/proofs.json.gz",
            "rank": "rank-certificates.json.gz"}[source]
    with gzip.open(FRONTIER / path, "rt") as stream:
        return json.load(stream)


def collect(n, j, m, prices):
    L = m - n - 2
    rows = fixed.model(n, m, j, ())
    multiple.orbit.orbits.add_orbit_rows(rows, rank, j, points=n)
    rows.add([(rank.S(b), n-b) for b in range(3, n-1)], "stars", bb=n)
    coefficients = Counter()
    affine_rhs = 0
    entropy_weight = 0
    for tag, price in prices:
        if type(price) is not int or price <= 0:
            raise ValueError("Invalid multiplier")
        if tag[0] == "triple-fibre":
            terms, rhs = multiple.fibre_row(n, j, tag)
        else:
            terms, rhs = fixed.inequality(n, rows, tag, L)
        if tag[0] == "en":
            entropy_weight += price
        else:
            affine_rhs += rhs * price
        for key, value in terms:
            coefficients[key] += price * value
    return coefficients, affine_rhs, entropy_weight


@cache
def omission_capacity(n, j, b):
    caps = fixed.caps(n, j)
    return 1 + sum(caps[h][b] if h in caps else comb(b,h) for h in range(3,b+1))


@cache
def mark_histograms(n, j, m):
    result = []
    for parts in partitions(n, n-4):
        marks = Counter(n-s for s in parts)
        marks[n-1] += n-len(parts)
        marks[n] = 1
        # An omission mark holds at least (m+1)/2 distinct subsets from the family.
        if any(omission_capacity(n,j,b) < (m+1)//2 for b in marks):
            continue
        result.append(tuple(marks.items()))
    return result


def layer_minimum(costs, count, incidence_cap):
    """Relax rank counts to reals; each vertex uses at most two ranks."""
    candidates = [count * cost for a, cost in costs if a * count <= incidence_cap]
    for (a, x), (b, y) in combinations(costs, 2):
        if a * count < incidence_cap < b * count:
            candidates.append((x * (b*count-incidence_cap) + y * (incidence_cap-a*count)) // (b-a))
    return min(candidates) if candidates else None


def margin(n, j, m, c, rhs):
    """Integer lower bound on twice the contradiction gap, minimized over star orders."""
    L, k = m-n-2, (m-1)//2-n
    ranks = range(4, n-1)
    residual = range(3, n-1)
    rmin, smin = Counter(), Counter()
    cube_min = 0
    for key, value in c.items():
        if key[0] in ("profile", "mark-profile"):
            a = key[5] + sum(h * v for h, v in enumerate(key[1:5]))
            dest = rmin if key[0] == "profile" else smin
            dest[a] = min(dest[a], value)
        elif key[0] == "cube":
            cube_min = min(cube_min, value)
        elif type(key[0]) is not int and key[0] not in ("S", "w"):
            raise ValueError(f"Unexpected variable {key}")

    residual_cost = {a: 2*(c[rank.F(a)]+rmin[a]) for a in residual}
    for a in ranks:
        triple_partner = min(c[rank.k(a,3,u)] for u in fixed.union_sizes(n,a,3))
        ordinary_partner = min((2 if a == b else 1) * c[rank.k(a,b,u)]
                               for b in ranks for u in fixed.union_sizes(n,a,b)
                               if a != b or u != a)
        residual_cost[a] += 2*j*triple_partner + (L-j-1)*ordinary_partner
    marked_cost = {b: 2*(c[rank.S(b)]+smin[b]) for b in range(4, n+1)}
    partner_cost = {(a,b): min(c[rank.W(a,b,u)] for u in fixed.union_sizes(n,a,b))
                    for a in residual for b in range(4, n+1)}
    constant = 2*(j*(j-1)*c[rank.k(3,3,6)] + j*cube_min - rhs)
    gaps = []
    for marks in mark_histograms(n, j, m):
        per_row = {a: residual_cost[a] + 2*sum(number * partner_cost[a,b] for b,number in marks)
                   for a in residual}
        comparisons = sum((n-1-b)*number for b, number in marks if b < n)
        bound = layer_minimum([(a, per_row[a]) for a in ranks], L-j, n*k-4*comparisons-3*j)
        if bound is not None:
            gaps.append(constant + j*per_row[3] + bound + sum(number*marked_cost[b] for b,number in marks))
    if not gaps:
        raise ValueError("Unexpected absence of candidate star orders")
    return min(gaps)


def run(n, j, source_size, source, last, direct):
    first = 135
    if not (16 <= n <= 18 and 2 <= j <= n//3 and first < last <= 229 and last % 2):
        raise ValueError("Outside the verified disjoint-triple range")
    prices = price_archive(source)[str(j) if source == "sixteen149" else f"{n}-{source_size}-{j}"]
    if source == "size139":
        prices = prices["prices"]
    left, b0, e0 = collect(n,j,first,prices)
    right, b1, e1 = collect(n,j,last,prices)
    if e0 != e1:
        raise ValueError("Entropy multiplier depends on family size")
    width = last-first
    keys = left.keys() | right.keys()
    omission_ranks = [tag[1] for tag, _ in prices if tag[0] == "omission_capacity"]
    for m in range(first, last+1, 2):
        if any(omission_capacity(n,j,b) >= (m+1)//2 for b in omission_ranks):
            raise ValueError(f"A priced omission-capacity row is unavailable at {(n,m,j)}")
        # Scale the interpolated inequality by width so every operation is integral.
        c = Counter({key:(last-m)*left[key]+(m-first)*right[key] for key in keys})
        rhs = (last-m)*b0 + (m-first)*b1
        if direct:
            original, b, e = collect(n,j,m,prices)
            if e != e0 or width*b != rhs or any(width*original[t] != c[t] for t in keys | original.keys()):
                raise ValueError(f"Direct coefficient mismatch at {(n,m,j)}")
        if e0:
            rhs += width*e0*fixed.entropy_rhs(n,m-n-2)
        if margin(n,j,m,c,rhs) <= 0:
            raise ValueError(f"Nonpositive all-orders separation at {(n,m,j)} from {source_size}")
    print(f"{n} points, {j} triples: one {source_size}-member price list covers odd {first}..{last}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--direct", dest="direct", action="store_true", default=True,
                       help="rebuild the full priced rows at each member count (default)")
    group.add_argument("--interpolate", dest="direct", action="store_false",
                       help="use affine row interpolation and check row activation at each member count")
    parser.add_argument("--four-lists", action="store_true",
                        help="check the four 149-member lists on sixteen points through 149 only")
    args = parser.parse_args()
    multiple.audit_trace_rows()
    if args.four_lists:
        selected = [c for c in CASES if c[0] == 16 and c[2] == 149]
        if sorted(c[1] for c in selected) != [2, 3, 4, 5] or min(c[4] for c in selected) < 149:
            raise ValueError("Incomplete four-list coverage")
        for n, j, source_size, source, _ in selected:
            run(n, j, source_size, source, 149, args.direct)
    else:
        for case in CASES:
            run(*case, args.direct)
