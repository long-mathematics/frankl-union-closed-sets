"""Verify the two-column distance bound on small labelled cubes."""
from itertools import combinations


def verify(n):
    cube_size = 1 << n
    tail_size = cube_size // 4
    families = pairs = rare_pairs = 0
    for mask in range(1, 1 << cube_size):
        rows = [row for row in range(cube_size) if mask & (1 << row)]
        if any(not mask & (1 << (x | y)) for x, y in combinations(rows, 2)):
            continue
        families += 1
        for i, j in combinations(range(n), 2):
            cells = [0] * 4
            for row in rows:
                cells[2 * ((row >> i) & 1) + ((row >> j) & 1)] += 1
            a, b, e, d = cells
            pairs += 1
            assert b * e <= tail_size * d
            if a - d > abs(b - e):
                distance = b + e
                assert distance**2 < 2 * tail_size * (len(rows) - distance)
                rare_pairs += 1
    print(f"n={n}: {families} nonempty families, {pairs} pairs, {rare_pairs} strictly rare pairs")


def verify_equal_cells(tail_size):
    count = 0
    for a in range(tail_size + 1):
        for b in range(tail_size + 1):
            for e in range(tail_size + 1):
                for d in range(a):
                    size = a + b + e + d
                    if 3 * size <= 4 * tail_size or a - d <= abs(b - e):
                        continue
                    if 4 * (b + e + 2 * d) <= 3 * size or b * e > d * tail_size:
                        continue
                    assert 9 * (tail_size - d)**2 < 7 * tail_size**2
                    count += 1
    print(f"M={tail_size}: {count} admissible four-cell counts satisfied the equal-cell bound")


if __name__ == "__main__":
    for n in range(2, 5):
        verify(n)
    verify_equal_cells(32)
