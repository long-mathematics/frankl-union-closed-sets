"""Two independent, finite tests of the local recognition and edge inequalities.

Run python3 -B small.py. The four-point search enumerates all union-closed
families, without requiring them to contain the empty set. For each generator
system it tests only those families stable under adjoining each generator.
The bounded weight tests supplement the general proofs in the manuscript.
"""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product


def bits(elements):
    return sum(1 << i for i in elements)


def petal(weights, edge, center):
    points = [i for i in range(len(weights)) if i != center and edge >> i & 1]
    return min(Fraction(sum(weights[i] for i in chosen), 2**t - 1)
               for t in range(1, len(points) + 1) for chosen in combinations(points, t))


def four_point_checks():
    n = 4
    masks = range(1 << n)
    edges = [s for s in masks if s.bit_count() >= 2]
    systems = []
    for size in range(1, len(edges) + 1):
        for gen in combinations(edges, size):
            if any((a & b).bit_count() > 1 for a, b in combinations(gen, 2)):
                continue
            if all(any(e >> i & 1 for e in gen) for i in range(n)):
                systems.append(gen)

    tests = set()
    for family in range(1, 1 << (1 << n)):
        rows = {s for s in masks if family >> s & 1}
        if any((a | b) not in rows for a, b in combinations(rows, 2)):
            continue
        stable = bits(e for e in edges if all((s | e) in rows for s in rows))
        balance = tuple(2 * sum(s >> i & 1 for s in rows) - len(rows) for i in range(n))
        tests.add((stable, balance))

    comparisons = 0
    for gen in systems:
        required = bits(gen)
        admissible = [balance for stable, balance in tests if stable & required == required]
        for w in product(range(3), repeat=n):
            if max(w) == 0:
                continue
            local = all(sum(petal(w, e, i) for e in gen if e >> i & 1) >= w[i] for i in range(n))
            extensions = all(sum(a*b for a, b in zip(w, balance)) >= 0 for balance in admissible)
            if local != extensions:
                raise ValueError(f"Recognition mismatch at generators {gen} and weights {w}")
            comparisons += 1
    return len(systems), comparisons


def edge_checks():
    trials = 0
    for k in range(1, 8):
        for w in combinations_with_replacement(range(1, 9), k + 1):
            total = Fraction(0)
            for i, weight in enumerate(w):
                remaining = w[:i] + w[i+1:]
                total += min(Fraction(sum(remaining[:t]), (2**t - 1) * weight)
                             for t in range(1, k + 1))
            if total < Fraction(k * (k+1), 2**k - 1):
                raise ValueError(f"Edge inequality failed for {w}")
            trials += 1
    return trials


if __name__ == "__main__":
    systems, comparisons = four_point_checks()
    trials = edge_checks()
    if (systems, comparisons, trials) != (70, 5600, 12861):
        raise ValueError("Incomplete finite inventory")
    print("Four-point systems, weight/system comparisons:", systems, comparisons)
    print("Exact edge lemma comparisons:", trials)
