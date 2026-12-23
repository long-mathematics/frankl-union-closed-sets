"""Exhaustive consistency checks on small cubes. No external packages."""
if not __debug__:
    raise RuntimeError("Enable assertions")


def check(n, rows, tally):
    N = 1 << n
    m = len(rows)
    bits = [1 << i for i in range(n)]
    tally[0] += 1
    shadow = {x | b for x in rows for b in bits} - rows
    interior = {x for x in range(N) if x not in shadow
                and all(x ^ b not in shadow for b in bits)}
    for b in bits:
        for val in (0, b):
            assert len(shadow) + sum(x & b == val for x in interior) <= N // 2
    if N-1 not in rows:
        return
    tally[1] += 1
    columns = [frozenset(x for x in rows if x & b) for b in bits]
    if any(2 * len(c) > m for c in columns):
        return
    tally[2] += 1
    if len(set(columns)) == n:
        assert 48*m < 17*N or m == N
        if all(2*len(c) == m for c in columns):
            assert N-1 in interior
    if 48*m >= 17*N:
        assert m == 1 << len(set(columns))
        assert len(set(columns)) >= n-1
    free = sum(b for b in bits if b in rows)
    residual = {x for x in rows if not x & free}
    assert len(residual) << free.bit_count() == m
    for s in range(1, N):
        if s & free:
            continue
        inside = sum(x | s == s for x in residual)
        assert 300*inside < 199*(1 << s.bit_count())


def run(n):
    rows = set()
    counts = [0, 0, 0]

    def visit(x):
        if x < 0:
            check(n, rows, counts)
            return
        visit(x-1)
        if all(x | y in rows for y in rows):
            rows.add(x)
            visit(x-1)
            rows.remove(x)

    visit((1 << n)-1)
    print(n, *counts)


if __name__ == '__main__':
    print('points closed full_ground at_most_half_on_full_ground')
    for dimension in range(1, 6):
        run(dimension)
