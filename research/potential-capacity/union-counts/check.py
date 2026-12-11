"""Check the signed event-energy bound and its exact finite-order obstruction."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb


def join(rows):
    result = 0
    for row in rows:
        result |= row
    return result


def solve(matrix, rhs):
    # Distinct principal-filter columns are independent on their own union rows.
    a = [[Q(x) for x in row] + [Q(y)] for row, y in zip(matrix, rhs)]
    for j in range(len(a)):
        pivot = a[j][j]
        assert pivot > 0
        a[j] = [x / pivot for x in a[j]]
        for k in range(len(a)):
            if k != j and a[k][j]:
                scale = a[k][j]
                a[k] = [x - scale * y for x, y in zip(a[k], a[j])]
    return [row[-1] for row in a]


def certificate(rows, i, k):
    marked = {s for s in rows if s & (1 << i)}
    anchors = sorted(s for s in marked if not any(t != s and (s & t) == t for t in marked))
    strata = [{join(choice) for choice in combinations(anchors, j)}
              for j in range(1, min(k, len(anchors)) + 1)]
    keys = sorted(set.union(*strata))
    def degree(s):
        return sum((s & t) == s for t in rows)
    b = [degree(s) for s in keys]
    g = [[degree(s | t) for t in keys] for s in keys]
    weights = solve(g, b)
    return sum(w*y for w, y in zip(weights, b))


def flag(r):
    bit = 1 << r
    return (set(range(bit)) - {1}) | {s | bit for s in range(1, bit)}


def main():
    checks = 0
    for mask in range(1, 1 << 8):
        rows = {s for s in range(8) if mask & (1 << s)}
        if any((s | t) not in rows for s in rows for t in rows):
            continue
        for i in range(3):
            degree = sum(bool(s & (1 << i)) for s in rows)
            if degree:
                k = (degree + 1).bit_length() - 1
                assert certificate(rows, i, k) == degree
                checks += 1
    print(f"Exact sparsity cutoff on {checks} nonzero columns of all labelled three-point union-closed families.")
    for r in range(2, 6):
        rows = flag(r)
        assert all((a | b) in rows for a in rows for b in rows)
        d = (1 << r) - 1
        assert len(rows) == 2*d and sum(bool(a & (1 << r)) for a in rows) == d
        for k in range(1, r + 1):
            dim = sum(comb(r, j) for j in range(k + 1))
            expected = d + 1 - Q(1 << r, dim)
            assert certificate(rows, r, k) == expected
            if k == 2:
                print(f"r={r}, m={2*d}, half={d}, four-anchor energy bound={expected}")
    print("All exact checks passed.")


if __name__ == "__main__":
    main()
