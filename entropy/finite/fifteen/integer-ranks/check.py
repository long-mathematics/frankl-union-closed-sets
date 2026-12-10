"""Replay rank-count bounds and products using exact integer arithmetic."""
from collections import Counter
from fractions import Fraction
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
import gzip
import json
from math import ceil, comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("fixed_size_rank", HERE.parents[1] / "rank-extension" / "check.py")
base = module_from_spec(spec)
spec.loader.exec_module(base)
rank = base.rank
RANKS = range(3, 14)


def require(condition, message):
    if not condition:
        raise ValueError(message)


class Case:
    def __init__(self, m, triples, branch=(), bases=()):
        require(m % 2 and 147 <= m <= 229 and 0 <= triples <= 5, "unsupported case")
        self.m = m
        self.triples = triples
        self.has_orbits = False
        self.residual = m - 17
        self.rows = base.model(15, m, triples, bases)
        self.bounds = {a: (0, self.residual) for a in RANKS}
        self.branch = tuple(branch)
        if branch:
            a, low, high = branch
            require(a in RANKS and 0 <= low <= high <= self.residual, "invalid branch")
            self.bounds[a] = low, high

    def add_orbits(self):
        if not self.has_orbits:
            from orbits import add_orbit_rows
            add_orbit_rows(self.rows, rank, self.triples)
            self.has_orbits = True

    def check_hypothesis(self, a, upper, value):
        require(a in RANKS and upper in (0, 1), "invalid rank bound")
        low, high = self.bounds[a]
        require(high <= value if upper else value <= low, "uncertified interval endpoint")

    @cache
    def inequality(self, tag):
        name, *args = tag
        if name in ("marked-profile", "resid-profile", "triple-type", "shadow", "completion", "union-traces"):
            self.add_orbits()
        if name == "floor-six":
            return [(x, -1) for a in range(3, 7) for x in (rank.F(a), rank.S(a))], -55
        if name == "32":
            return [(rank.F(3), 32)] + [(x, -1) for b in range(3, 13)
                        for x in (rank.k(3, b, b+3), rank.W(3, b, b+3))], 0
        if name == "stars":
            return [(rank.S(a), 15-a) for a in RANKS], 15
        if name == "int":
            lo, hi, degree, outside, t = args
            require(lo in RANKS and hi in RANKS and lo <= hi and type(t) is int
                    and 0 <= degree <= 15 and outside in (0, 1), "invalid integer moment")
            sizes = range(lo, hi+1)
            terms = [(rank.F(a), (2*t+1)*comb(15-a if outside else a, degree)) for a in sizes]
            terms.extend((rank.k(a, b, u), -comb(15-u if outside else a+b-u, degree))
                         for a in sizes for b in sizes for u in base.union_sizes(15, a, b))
            return terms, comb(15, degree)*t*(t+1)
        if name in ("condlo", "condhi"):
            a, b = args
            require(self.branch and a == self.branch[0] and b in RANKS, "missing rank split")
            sign = 1 if name == "condhi" else -1
            endpoint = self.branch[2] if sign == 1 else self.branch[1]
            terms = [(rank.k(a, b, u), sign) for u in base.union_sizes(15, a, b)]
            return terms + [(rank.F(b), -sign*endpoint)], 0
        if name == "limit":
            a, upper, value = args
            self.check_hypothesis(a, upper, value)
            sign = 1 if upper else -1
            return [(rank.F(a), sign)], sign*value
        if name == "product":
            a, b, up_a, up_b, x, y = args
            self.check_hypothesis(a, up_a, x)
            self.check_hypothesis(b, up_b, y)
            sign = 1 if up_a != up_b else -1
            terms = [(rank.k(a, b, u), sign) for u in base.union_sizes(15, a, b)]
            return terms + [(rank.F(a), -sign*y), (rank.F(b), -sign*x)], -sign*x*y
        return base.inequality(15, self.rows, tag, self.residual)

    @cache
    def sparse(self, tag):
        terms, rhs = self.inequality(tag)
        c = Counter()
        for key, value in terms:
            c[key] += value
        return [(k, v) for k, v in c.items() if v], rhs

    def lower_bound(self, tags, weights, objective, denominator):
        require(type(denominator) is int and denominator > 0, "invalid denominator")
        c = Counter()
        rhs = 0
        for idx, price in weights:
            require(type(idx) is int and 0 <= idx < len(tags)
                    and type(price) is int and price > 0, "invalid weight")
            terms, value = self.sparse(tags[idx])
            rhs += price*value
            for key, coefficient in terms:
                c[key] += price*coefficient
        if objective:
            a, sign = objective
            require(a in RANKS and sign in (-1, 1), "invalid objective")
            c[rank.F(a)] += denominator*sign
        L = self.residual
        mass = {"y": L*L, "w": 16*L, "S": 16, "cube": L, "profile": L, "mark-profile": 16}
        minima = dict.fromkeys(mass, 0)
        for key, coefficient in c.items():
            block = "y" if isinstance(key[0], int) else key[0]
            minima[block] = min(minima[block], coefficient)
        return Fraction(sum(mass[k]*minima[k] for k in mass)-rhs, denominator)


def verify(data):
    m, j, all_tags, rounds, *branches = data
    require(len(branches) <= 1, "too many branch specifications")
    tags = list(map(tuple, all_tags))
    case = Case(m, j, branches[0] if branches else ())
    contradiction = False
    steps = 0
    for batch in rounds:
        next_bounds = dict(case.bounds)
        for objective, denominator, weights in batch:
            require(not contradiction, "data after contradiction")
            value = case.lower_bound(tags, weights, objective, denominator)
            steps += 1
            if not objective:
                require(value > 0, "infeasibility margin not positive")
                contradiction = True
                continue
            a, sign = objective
            low, high = next_bounds[a]
            if sign == 1:
                low = max(low, ceil(value))
            else:
                high = min(high, -ceil(value))
            next_bounds[a] = low, high
            if low > high:
                contradiction = True
        case.bounds = next_bounds
    require(contradiction, "no contradiction")
    return m, j, steps


if __name__ == "__main__":
    with gzip.open(HERE / "certificates.json.gz", "rt") as source:
        cases = json.load(source)
    checked = set()
    split_counts = {}
    for data in cases:
        m, j, steps = verify(data)
        if len(data) == 4:
            checked.add((m, j))
        else:
            a, low, high = data[4]
            split_counts.setdefault((m,j,a), set()).update(range(low, high+1))
        split = f", rank {data[4][0]} in {data[4][1:]}" if len(data) == 5 else ""
        print(f"{m} members, {j} triples{split}, {steps} weighted comparisons passed")
    for (m,j,a), counts in split_counts.items():
        if counts == set(range(m-17+1)):
            checked.add((m,j))
    require(all((147,j) in checked for j in range(4)), "incomplete 147-member coverage")
    require(all((149,j) in checked for j in range(5)), "incomplete 149-member coverage")
    for j, first, last in [(2,151,155), (3,151,171), (4,151,171), (5,157,229)]:
        require(all((m,j) in checked for m in range(first, last+1, 2)),
                f"incomplete higher-size coverage for {j} triples")
