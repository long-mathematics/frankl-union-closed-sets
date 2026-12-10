"""Verify fixed-size rank certificates by summing integer inequalities."""
from collections import Counter
from functools import cache
import gzip
from itertools import combinations_with_replacement
import json
from math import comb
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "rank-entropy"))
import verify as rank


def require(condition, message):
    if not condition:
        raise ValueError(message)


def caps(n, triples):
    # Every two triples are disjoint in the range checked here.
    upper = {3: {r: min(triples, r // 3) for r in range(3, n + 1)},
             4: {4: 1, 5: 4, 6: 6, 7: 9, 8: 11},
             5: {5: 1, 6: 6, 7: 13},
             6: {6: 1, 7: 7, 8: 25}}
    for k, table in upper.items():
        for r in range(max(table) + 1, n + 1):
            table[r] = r * table[r - 1] // (r - k)
    return upper


def model(n, m, triples, bases, minimum_five=False):
    A = range(3, n - 1)
    residual = m - n - 2
    rows = rank.Rows()
    rank.model(rows, n, residual)
    cap = caps(n, triples)

    def count_sets(b):
        return [rank.S(b)] + ([rank.F(b)] if b in A else [])

    def partners(a, b, u):
        return [rank.k(a, b, u), rank.W(a, b, u)]

    for a in A:
        totals = [(p, 1) for u in range(a, min(a + 3, n) + 1)
                  for p in partners(a, 3, u)]
        rows.eq(totals + [(rank.F(a), -triples)], "count", a)
    for i in range(1, triples + 1):
        rows.add([(p, -1) for p in count_sets(3*i)], "unions", i, bb=-comb(triples, i))
    if n == 15:
        rows.add([(p, -1) for b in range(3, 6) for p in count_sets(b)], "small", bb=-30)

    if minimum_five:
        require(n == 15 and triples == 0 and not bases, "minimum-five scope")
        rows.add([(p, 1) for p in count_sets(4)], "min5")

    for a in A:
        for b, table in cap.items():
            if b <= a:
                rows.add([(p, 1) for p in partners(a, b, a)] + [(rank.F(a), -table[a])],
                         "fc_inside", a, b)
            for u in range(max(a, b), min(a + b, n) + 1):
                intersection = a + b - u
                bound = table[u] * comb(b, intersection)
                if a in cap:
                    choices = min(table[u], comb(a, intersection))
                    bound = min(bound, cap[a][u] * choices)
                rows.add([(rank.k(a, b, u), 1)] + [(p, -bound) for p in count_sets(u)],
                         "fc_union", a, b, u)
        potential = 1 + sum(cap[b][a] if b in cap else comb(a, b) for b in range(3, a + 1))
        if potential < (m + 1) // 2:
            rows.add([(rank.S(a), 1)], "omission_capacity", a)

    rows.add([(("cube", r), 1) for r in range(3, 8)], "cube-base")
    disjoint = [(p, b) for b in range(3, n - 2) for p in partners(3, b, b + 3)]
    # In the minimum-five hypothesis there are no triple anchors.
    disjoint_lower = 32 if minimum_five else 29
    rows.add([(rank.F(3), disjoint_lower)] + [(p, -1) for p, b in disjoint], "disjoint")
    rows.add([(rank.F(3), 14*(n-3))] + [(p, b - (n-3)) for p, b in disjoint], "missing")
    if bases:
        require(n == 15 and len(bases) == triples and all(8 <= r <= 12 for r in bases), "bad cube sizes")
        for r in range(8, 13):
            rows.eq([(("cube", r), 1)], "base-size", r, bb=bases.count(r))
        for b in range(3, n - 2):
            # Every set avoiding a given triple lies in its maximal disjoint member.
            bound = sum(cap[b][r] if b in cap and b <= r else comb(r, b) for r in bases)
            rows.add([(p, 1) for p in partners(3, b, b + 3)], "base-layer", b, bb=bound)
        rows.add([(p, b - max(bases)) for p, b in disjoint], "base-missing",
                 bb=-14 * sum(bases))
    return rows


def union_sizes(n, a, b):
    return range(max(a, b), min(n, a + b) + 1)


@cache
def entropy_rhs(n, residual):
    return residual**2 * (2 * rank.logs(residual)[1] - rank.LOG) - rank.entropy(n, residual)


def inequality(n, rows, tag, residual):
    A = range(3, n - 1)
    name, *args = tag
    if name == "en":
        require(len(args) == n - 2 and all(type(a) is int and a > 0 for a in args),
                "invalid entropy weights")
        logs = {u: rank.logs(w, rank.WT)[0] for u, w in enumerate(args, 3)}
        terms = [(rank.k(a, b, u), logs[u]) for a in A for b in A for u in union_sizes(n, a, b)]
        for u, w in enumerate(args, 3):
            coef = -(rank.LOG // rank.WT) * w
            terms.append((rank.S(u), coef))
            if u in A:
                terms.append((rank.F(u), coef))
        return terms, entropy_rhs(n, residual)
    if name == "gram":
        degree, *vec = args
        require(all(type(a) is int for a in args) and 0 <= degree <= n // 2, "bad Gram degree")
        ranks = range(max(3, degree), min(n - 2, n - degree) + 1)
        require(len(vec) == len(ranks), "bad Gram vector")
        terms = [(rank.k(a, b, u), -x*y*rank.gram(n, a, b, u, degree))
                 for a, x in zip(ranks, vec) for b, y in zip(ranks, vec) if x and y
                 for u in union_sizes(n, a, b)]
        return terms, 0
    return rows[tuple(tag)]


def verify(n, m, triples, bases, prices, minimum_five=False):
    max_size = 511 if minimum_five else 155
    higher_frontier = 19 <= n <= 21 and 139 <= m <= 149 and not bases and not minimum_five
    require((15 <= n <= 18 and 135 <= m <= max_size or higher_frontier)
            and m % 2 == 1 and 0 <= triples <= n//3,
            "unsupported case")
    residual = m - n - 2
    rows = model(n, m, triples, bases, minimum_five)
    combined = Counter()
    rhs = 0
    for tag, price in prices:
        require(type(price) is int and price > 0, "invalid price")
        terms, bound = inequality(n, rows, tag, residual)
        rhs += bound * price
        for key, coef in terms:
            combined[key] += coef * price
    mass = {"y": residual**2, "w": (n + 1)*residual, "S": n + 1, "cube": residual}
    minima = dict.fromkeys(mass, 0)
    for key, coef in combined.items():
        block = "y" if isinstance(key[0], int) else key[0]
        minima[block] = min(minima[block], coef)
    require(sum(mass[t] * minima[t] for t in mass) > rhs,
            f"nonpositive contradiction margin for {(m, triples, bases)}")


def main():
    with gzip.open(HERE / "certificates.json.gz", "rt") as f:
        proofs = json.load(f)
    seen = set()
    for key, prices in proofs.items():
        n, m, triples, *profile = map(int, key.split("-"))
        verify(n, m, triples, tuple(profile), prices)
        seen.add((n, m, triples, tuple(profile)))
    full = [(15, 143), (15, 145), (16, 137), (17, 135), (18, 135)]
    for n, m in full:
        for j in range(n // 3 + 1):
            if (n, m, j, ()) in seen:
                continue
            require(n == 15 and j > 0, f"missing case {(n,m,j)}")
            profiles = combinations_with_replacement(range(8, 13), j)
            require(all((n, m, j, p) in seen for p in profiles), f"incomplete branches for {(n,m,j)}")
    counts = Counter((n, m) for n, m, j, r in seen)
    for (n, m), count in sorted(counts.items()):
        scope = "complete" if (n, m) in full else "partial"
        print(f"{n} points, {m} members: {count} exact certificates ({scope})")
    with gzip.open(HERE / "minimum-five.json.gz", "rt") as f:
        minimum_five_proofs = json.load(f)
    required_sizes = range(147, 245, 2)
    require(set(minimum_five_proofs) == {str(m) for m in required_sizes},
            "incomplete minimum-five range")
    for m in required_sizes:
        verify(15, m, 0, (), minimum_five_proofs[str(m)], minimum_five=True)
    print("15 points, minimum size at least five: all 49 odd sizes from 147 to 243 excluded")
    print("All specified cases passed.")


if __name__ == "__main__":
    main()
