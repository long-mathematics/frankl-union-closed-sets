"""Exact tests of the grounded join network and the four-cycle obstruction."""
from fractions import Fraction as Q
from itertools import combinations


def demand(ok, reason):
    if not ok:
        raise ValueError(reason)


def closed(rows):
    return all(a | b in rows for a, b in combinations(rows, 2))


def laplacian(rows):
    index = {a: j for j, a in enumerate(rows)}
    mat = [[0 for _ in rows] for _ in rows]
    for p, a in enumerate(rows):
        for b in rows:
            q = index[a | b]
            if p != q:
                mat[p][p] += 1
                mat[q][q] += 1
                mat[p][q] -= 1
                mat[q][p] -= 1
    return mat


def solve(mat, rhs):
    size = len(rhs)
    aug = [list(map(Q, row)) + [Q(v)] for row, v in zip(mat, rhs)]
    for i in range(size):
        # All leading principal minors are positive for a grounded Laplacian.
        pivot = aug[i][i]
        demand(pivot > 0, "Nonpositive pivot")
        aug[i] = [u / pivot for u in aug[i]]
        for j in range(size):
            if j != i:
                factor = aug[j][i]
                aug[j] = [x-factor*y for x, y in zip(aug[j], aug[i])]
    return [row[-1] for row in aug]


def variance(v):
    center = sum(v) / len(v)
    return sum((x-center)**2 for x in v) / len(v)


def check_field(family, i, j):
    rows = sorted(family)
    inside = [a for a in rows if not a & (1 << i)]
    boundary = [a for a in rows if a & (1 << i)]
    d, size = len(boundary), len(inside)
    lap = laplacian(rows)
    block = [[lap[rows.index(a)][rows.index(b)] for b in inside] for a in inside]
    child = laplacian(inside)
    for k in range(size):
        child[k][k] += d
    demand(block == child, "Grounded block identity")
    if 0 in inside and size >= 2:
        gap = Q(size+2, 2)
        for a in range(size):
            green = solve(block, [int(p == a) for p in range(size)])
            cap = 1 / green[a]
            demand(cap >= size*d*(d+gap)/(size*d+gap), "Point capacity")
    rhs = [sum(bool((a | b) & (1 << j)) for b in boundary) for a in inside]
    h = solve(block, rhs)
    g = [Q(x, d) for x in rhs]
    demand(sum(h) == sum(g), "Harmonic boundary mean")
    if variance(g) == 0:
        demand(variance(h) == 0, "Constant signal")
        return None
    ratio = variance(h) / variance(g)
    if 0 in inside and size >= 2:
        demand(ratio <= Q(2*d, 2*d+size+2)**2, "Variance contraction")
    return ratio


def verify_sum_of_squares(rows):
    n = len(rows)
    lap = laplacian(rows)
    # Twice the join Laplacian minus the complete-graph Laplacian equals
    # a sum of outer products of 2e_(a union b)-e_a-e_b.
    identity = [[2*lap[p][q] - (n-1 if p == q else -1)
                 for q in range(n)] for p in range(n)]
    for p, q in combinations(range(n), 2):
        joined = rows.index(rows[p] | rows[q])
        for s, u in ((p, -1), (q, -1), (joined, 2)):
            for t, v in ((p, -1), (q, -1), (joined, 2)):
                identity[s][t] -= u*v
    demand(not any(any(row) for row in identity), "Sum of squares matrix identity")


def top_minima(rows, n):
    top = (1 << n)-1
    return [min(sum(a | b == top for a in rows if not a & (1 << i))
                for b in rows if b & (1 << i)) for i in range(n)]


def exhaustive():
    counts = []
    first = None
    for n in range(1, 5):
        top = (1 << n)-1
        count = 0
        for k in range(top):
            for middle in combinations(range(1, top), k):
                rows = sorted({0, top, *middle})
                if not closed(rows):
                    continue
                if any(all(bool(a & 1 << i) == bool(a & 1 << j) for a in rows)
                       for i, j in combinations(range(n), 2)):
                    continue
                verify_sum_of_squares(rows)
                count += 1
                if not first and min(top_minima(rows, n)) >= 2:
                    first = (n, len(rows), rows)
        counts.append(count)
    print("Separating families with empty and top checked through four points:", counts)
    demand(first == (4, 10, [0, 3, 5, 7, 10, 11, 12, 13, 14, 15]), "First obstruction")
    print("Smallest ground, then size, with every partner overloading the top:", first)


if __name__ == "__main__":
    exhaustive()
    cycle = [0, 3, 5, 7, 10, 11, 12, 13, 14, 15]
    demo = [0, 1, 2, 3, 5, 7]
    square = [0, 1, 2, 3]
    print("Four-cycle minimum top loads:", top_minima(cycle, 4))
    for rows, i, j in [(cycle, 0, 1), (cycle, 0, 3), (demo, 0, 1), (square, 0, 1)]:
        print(f"Boundary bit {j}, grounded bit {i}, {len(rows)} rows: variance ratio {check_field(rows, i, j)}.")
    demand(check_field(demo, 0, 1) == Q(4,9), "Abundant-coordinate example")
    demand(check_field(square, 0, 1) == Q(1,4), "Boolean square obstruction")
