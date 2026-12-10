"""Verify the fifteen-point fixed-rank count splits and their exact integer rays."""

from collections import Counter
from functools import cache
import gzip
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIFTEEN = HERE.parent


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


extension = load_module("fixed_size_rank", FIFTEEN.parent / "rank-extension/check.py")
trace = load_module("trace_catalogue", FIFTEEN / "moments/check.py")
rank = extension.rank
require = extension.require


@cache
def valid_fibre(a, low, normal):
    weights, bound = normal[:-1], normal[-1]
    require(len(weights) == a - low, "incorrect number of trace weights")
    profiles = trace.occupied_profiles(a, low)
    require(all(sum(c * p for c, p in zip(weights, profile)) <= bound for profile in profiles),
            "a trace profile violates the proposed inequality")
    return True


def extra_rows(rows, k, lower, upper):
    ranks = range(3, 14)

    def counts(b):
        return (rank.F(b), rank.S(b))

    rows.add([(t, -1) for b in range(3, 7) for t in counts(b)], "rank6floor", bb=-55)
    rows.add([(t, -1) for t in counts(k)], "minimum-count", bb=-lower)
    rows.add([(t, 1) for t in counts(k)], "maximum-count", bb=upper)
    for a in ranks:
        terms = [(t, 1) for u in extension.union_sizes(15, a, k)
                 for t in (rank.k(a, k, u), rank.W(a, k, u))]
        rows.add(terms + [(rank.F(a), -upper)], "conditional-hi", a)
        rows.add([(t, -c) for t, c in terms] + [(rank.F(a), lower)], "conditional-lo", a)


def fibre_row(k, tag):
    _, a, e, *normal = tag
    require(all(type(v) is int for v in tag[1:]), "nonintegral fibre parameter")
    require(k <= a <= 5 and 1 <= e <= 15 - a, "invalid anchor or exterior index")
    low = max(0, k - e)
    valid_fibre(a, low, tuple(normal))
    # Each trace weight is summed over all exterior bases of size e and all
    # residual anchors of size a. The top trace is counted in each occupied fibre.
    terms = []
    for j, coefficient in zip(range(low, a + 1), [*normal[:-1], -normal[-1]]):
        b = e + j
        if b <= 13:
            terms.append((rank.k(a, b, a + e), coefficient))
        terms.append((rank.W(a, b, a + e), coefficient))
    return terms, 0


def margin(m, k, lo, hi, prices):
    require(k in (4, 5) and 1 <= lo <= hi, "invalid rank count case")
    require(m >= 147 and m % 2 == 1, "invalid normalized size")
    rows = extension.model(15, m, 0, (), minimum_five=(k == 5))
    extra_rows(rows, k, lo, hi)
    rows.add([(rank.S(a), 15 - a) for a in range(3, 14)], "stars", bb=15)
    L = m - 17
    total = Counter()
    rhs = 0
    for tag, price in prices:
        require(type(price) is int and price > 0, "invalid multiplier")
        terms, bound = (fibre_row(k, tag) if tag[0] == "fibre" else
                        extension.inequality(15, rows, tag, L))
        rhs += price * bound
        for key, coefficient in terms:
            total[key] += price * coefficient

    # A symmetric residual pair variable may represent both orientations.
    # The sum of *distinct* nonnegative variables is at most L^2.
    masses = {"y": L * L, "w": 16 * L, "S": 16, "cube": L}
    least = dict.fromkeys(masses, 0)
    for key, value in total.items():
        block = "y" if isinstance(key[0], int) else key[0]
        least[block] = min(least[block], value)
    gap = sum(least[block] * masses[block] for block in masses) - rhs
    require(gap > 0, f"nonpositive exact gap at {(m, k, lo, hi)}")
    return gap


def main():
    with gzip.open(HERE / "certificates.json.gz", "rt", encoding="utf-8") as f:
        cases = json.load(f)
    covered = {}
    for m, k, lower, upper, prices in cases:
        margin(m, k, lower, upper, prices)
        known = covered.setdefault((m, k), set())
        branch = set(range(lower, upper + 1))
        require(not known.intersection(branch), "overlapping count intervals")
        known.update(branch)

    required = {(147, 4): set(range(1, 139)), (245, 5): set(range(53, 992)),
                (149, 4): set(range(1, 139)) - set(range(26, 31)),
                (151, 4): set(range(1, 139)) - set(range(23, 33)),
                (247, 5): set(range(53, 992)) - set(range(69, 73))}
    require(covered == required, "case coverage differs from the stated exclusions")
    print(f"Passed {len(cases)} exact leaves.")
    print("147, minimum four: excluded every count from 1 through 138.")
    print("245, minimum five: excluded every count from 53 through 991.")
    print("149, minimum four: the remaining four-set counts are 26 through 30.")
    print("151, minimum four: the remaining four-set counts are 23 through 32.")
    print("247, minimum five: the remaining five-set counts are 69 through 72.")


if __name__ == "__main__":
    main()
