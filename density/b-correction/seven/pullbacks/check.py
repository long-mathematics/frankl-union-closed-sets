"""Integer checks for merging two binary input columns."""
from itertools import combinations, combinations_with_replacement, product


def words(columns, rank):
    return [sum(((chi & v).bit_count() % 2) << j for j, v in enumerate(columns))
            for chi in range(1 << rank)]


def face_check():
    for a, b, c, d in product((-1, 1), repeat=4):
        sides = abs(a-b)+abs(c-d)+abs(a-c)+abs(b-d)
        diagonals = abs(a-d)+abs(b-c)
        assert abs(a-b-c+d) <= sides-diagonals
    print("Boolean face inequality: all 16 sign patterns")


def quotient_check():
    rank = 3
    npoints = 1 << rank
    cases = 0
    tests = []
    for mask in range(1 << npoints):
        values = [1 if mask & (1 << y) else -1 for y in range(npoints)]
        bias = [abs(sum(s * (-1)**((chi & y).bit_count() % 2)
                        for y, s in enumerate(values))) for chi in range(npoints)]
        costs = [sum(values[y] != values[y ^ v] for y in range(npoints))
                 for v in range(npoints)]
        tests.append((bias, costs))
    for extras in combinations_with_replacement(range(npoints), 2):
        columns = [1, 2, 4, *extras]
        old = words(columns, rank)
        for i, j in combinations(range(len(columns)), 2):
            both = (1 << i) | (1 << j)
            if both in old or sum(u.bit_count() == 3 and u & both == both for u in old) > 1:
                continue
            merged = [v for p, v in enumerate(columns) if p not in (i, j)]
            merged.append(columns[i] ^ columns[j])
            new = words(merged, rank)
            assert len(set(new)) == npoints
            for bias, costs in tests:
                before = sum(b for b, u in zip(bias, old) if u.bit_count() == 1)
                after = sum(b for b, u in zip(bias, new) if u.bit_count() == 1)
                assert after >= before
                assert sum(costs[v] for v in columns)+before >= sum(costs[v] for v in merged)+after
                cases += 1
    print(f"Rank-three merges on every sign function for tested columns: {cases}")


def core_check(length, expected):
    shapes = set()
    tested = 0
    for checks in combinations_with_replacement(range(4), length):
        support = set(checks) - {0}
        if len(support) < 2:
            continue
        tested += 1
        if any(p != q and checks.count(p ^ q)-int(p == 0)-int(q == 0) <= 1
               for p, q in combinations(checks, 2)):
            continue
        counts = tuple(sorted(checks.count(v) for v in (1, 2, 3)))
        assert counts[0] >= 2
        shapes.add((checks.count(0), counts))
    assert shapes == expected
    print(f"Spanning {length}-column check-label multisets tested: {tested}")
    print("Irreducible check-label multiplicities (zero count, three nonzero counts):")
    for shape in sorted(shapes):
        print(shape)
    for t in range(3, 64):
        assert 2*((1 << t)-1) > t+length-2
    print(f"Counting obstruction for nullity >=3 starts at 14 > {length+1} and the gap increases.")


if __name__ == "__main__":
    face_check()
    quotient_check()
    core_check(8, {(0, (2, 2, 4)), (0, (2, 3, 3))})
    core_check(9, {(0, (2, 2, 5)), (0, (2, 3, 4)), (0, (3, 3, 3))})
