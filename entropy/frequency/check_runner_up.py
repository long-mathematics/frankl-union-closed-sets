"""Check the conditional incidence inequality on all union-closed families through four points."""
from collections import Counter
from itertools import combinations
from math import prod


def check_deletions(rows, n, degrees):
    for cap in range(1, max(degrees) + 1):
        retained = set(rows)
        current = list(degrees)
        for i in range(n):
            if current[i] <= cap:
                continue
            # Ascending cardinality deletes an inclusion-minimal row containing i at each step.
            choices = sorted((a for a in retained if a & (1 << i)), key=int.bit_count)
            for row in choices[:current[i] - cap]:
                retained.remove(row)
                for j in range(n):
                    current[j] -= (row >> j) & 1
        assert all(a | b in retained for a, b in combinations(retained, 2))
        assert max(current) <= cap
        assert len(retained) >= len(rows) - sum(max(0, d - cap) for d in degrees)


def check(n):
    full = (1 << n) - 1
    count = 0
    for code in range(1, 1 << (full + 1)):
        rows = [a for a in range(full + 1) if code & (1 << a)]
        if rows[-1] != full or any(not code & (1 << (a | b)) for a, b in combinations(rows, 2)):
            continue
        degrees = [sum((a >> i) & 1 for a in rows) for i in range(n)]
        check_deletions(rows, n, degrees)
        columns = {tuple((a >> i) & 1 for a in rows) for i in range(n)}
        if n >= 2 and len(columns) == n:
            assert sorted(degrees)[-2] >= n - 1
        for mask in range(full + 1):
            sizes = Counter(a & mask for a in rows)
            total = sum(d for i, d in enumerate(degrees) if not mask & (1 << i))
            assert prod(s ** s for s in sizes.values()) <= 1 << (2 * total)
        count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    for ground in range(1, 5):
        print(f"{ground} points: {check(ground)} full-support families checked for every coordinate mask.")
