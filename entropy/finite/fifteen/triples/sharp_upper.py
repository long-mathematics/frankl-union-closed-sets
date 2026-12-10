"""Exact upper bounds for the infimum of the largest marked frequency.
Run with Python 3.10+ from any directory. No external files or packages.

Each pair (d,m) means m copies of H_d = 2^(V minus d) joined with G,
where G is the union closure of the listed triples and the empty set.
d is the mask of omitted points, with bit 0 standing for point 1.
Copies are counted with multiplicity only in the limiting calculation.
The construction below uses no repeated sets.

For each copy assign one disjoint block of b new coordinates. At the
empty exterior place G. At the full exterior place the entire cube on V.
At each exterior missing a nonempty subset of exactly one block, place
that copy's H_d. There are 2^b-1 such exterior masks per copy. All other
fibres are empty. This is union-closed: branches meet at the full exterior
and joining the empty exterior preserves every H_d. The marked frequencies
tend to the checked fractions as b tends to infinity.
"""
from fractions import Fraction

if not __debug__:
    raise SystemExit("Run without -O or -OO.")

UPPER = {
    "P1": ("123", 4, 9, [(6,1), (5,1), (3,1)]),
    "P2": ("123 345", 23, 47, [(24,1), (4,1), (3,1)]),
    "P3": ("123 345 567", 233, 469, [(16,28), (8,15), (4,28), (99,64)]),
    "P4": ("123 345 567 789", 1093, 2189,
           [(64,1252), (32,1173), (16,2484), (8,1173), (4,1252),
            (388,2304), (67,2304)]),
    "D2": ("123 124", 27, 55, [(8,1), (4,1), (3,5)]),
    "D3": ("123 124 356", 278, 559, [(48,1), (56,20), (4,16), (3,42)]),
    "D4": ("123 124 356 678", 2171, 4345,
           [(32,6020), (16,525), (24,4536), (4,7280), (3,10200),
            (131,5280), (67,5280)]),
}


def check(name):
    text, p, q, copies = UPPER[name]
    T = [sum(1 << (int(i)-1) for i in s) for s in text.split()]
    G = {0}
    for t in T:
        G |= {x | t for x in G}
    N = max(G)+1
    n = (N-1).bit_length()
    assert 1 << n == N and sum(m for d,m in copies) >= 2
    total, freq = 0, [0]*n
    for d, m in copies:
        assert 0 < d < N and m > 0
        H = {x | g for x in range(N) if x & d == 0 for g in G}
        assert G <= H and all((x | y) in H for x in H for y in H)
        total += m*len(H)
        for i in range(n):
            freq[i] += m*sum((x >> i) & 1 for x in H)
    assert 0 < 2*p < q and all(q*x == p*total for x in freq)
    print(name, Fraction(p, q), "equal marked counts", freq[0], "of", total)


if __name__ == "__main__":
    for name in UPPER:
        check(name)
    print("PASS")
