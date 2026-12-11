"""Exact checks for the exponential-moment bound on exceptional generators."""
from fractions import Fraction
from itertools import combinations
from math import comb


def unions(generators):
    family = {0}
    for g in generators:
        family |= {a | g for a in family}
    return family


def main():
    types = ("abc", "abc cde", "abc abd", "abc cde efg", "abc abd cef",
             "abc cde efg ghi", "abc abd cef fgh")
    for edges in types:
        family = unions(sum(1 << (ord(v) - ord("a")) for v in e) for e in edges.split())
        max_degree = max(sum(bool(s & (1 << j)) for s in family) for j in range(9))
        print(edges, len(family), max_degree)
        if edges != "abc":
            assert Fraction(max_degree, len(family)) in (Fraction(3, 4), Fraction(5, 7))

    # Test the weighted counting step on overlapping translations of a product,
    # for many choices of exceptions, including repeated representations.
    base = unions([7, 28, 32, 64])
    def weight(s):
        return Fraction(1, (3 if s & 4 else 1) * (2 if s & 32 else 1))
    total = sum(weight(s) for s in base)
    choices = (0, 1, 17, 32, 45, 99, 113, 128, 192, 255)
    for q in range(4):
        for extra in combinations(choices, q):
            expanded = {a | b for a in base for b in unions(extra)}
            assert len(expanded) >= len(base)
            assert sum(weight(s) for s in expanded) <= (1 << q) * total

    q = 4
    isolated = sum(comb(q, j) for j in range(3, q + 1))
    # Both categories attain their largest support at four triples: P4 uses
    # nine points and D4 uses eight.
    candidates = [(u, v) for u in range(40) for v in range(40)
                  if 4**q * Fraction(3, 4)**u * Fraction(40, 49)**v > 1]
    assert 4**q * Fraction(40, 49)**40 < 1
    max_large = max(u + v for u, v in candidates)
    max_support = max(9*u + 8*v for u, v in candidates)
    points = 3*isolated + max_support + (1 << q) - 1
    triples = isolated + 4*max_large
    print(f"Four exceptions: at most {isolated} isolated triples, {max_large} larger components, {max_support} points in larger components, {points} distinct points, {triples} triples.")
    print("All checks passed.")


if __name__ == "__main__":
    main()
