"""Exact Schur-complement gains on every union-closed family on three points."""
from fractions import Fraction as Q


def inverse(matrix):
    n = len(matrix)
    a = [[Q(x) for x in row] + [Q(i == j) for j in range(n)]
         for i, row in enumerate(matrix)]
    for i in range(n):
        p = next(j for j in range(i, n) if a[j][i])
        a[i], a[p] = a[p], a[i]
        z = a[i][i]
        a[i] = [x / z for x in a[i]]
        for j in range(n):
            if j != i:
                z = a[j][i]
                a[j] = [x - z * y for x, y in zip(a[j], a[i])]
    return [row[n:] for row in a]


def quadratic(a, matrix, b):
    return sum(x * y * matrix[i][j]
               for i, x in enumerate(a) for j, y in enumerate(b))


def check():
    families = active = gains = 0
    for mask in range(1, 256):
        family = [x for x in range(8) if mask >> x & 1]
        if any(not (mask >> (x | y) & 1) for x in family for y in family):
            continue
        families += 1
        for i in range(3):
            flagged = [x for x in family if x >> i & 1]
            if not flagged:
                continue
            active += 1
            anchors = [x for x in flagged if not any(
                y != x and y & x == y for y in flagged)]
            joins = set(anchors)
            for a in anchors:
                joins.update([a | b for b in joins])
            joins = sorted(joins, key=lambda x: (x.bit_count(), x))
            count = lambda a: sum(x & a == a for x in family)
            dictionary = []
            previous = Q(0)
            for h in joins:
                if dictionary:
                    b = [count(x) for x in dictionary]
                    gram = [[count(x | y) for y in dictionary] for x in dictionary]
                    inv = inverse(gram)
                    g = [count(x | h) for x in dictionary]
                    den = count(h) - quadratic(g, inv, g)
                    residual = count(h) - quadratic(g, inv, b)
                    assert den > 0
                    gain = residual * residual / den
                else:
                    gain = Q(count(h))
                dictionary.append(h)
                b = [count(x) for x in dictionary]
                gram = [[count(x | y) for y in dictionary] for x in dictionary]
                current = quadratic(b, inverse(gram), b)
                assert current == previous + gain
                assert previous <= current <= len(flagged)
                previous = current
                gains += 1
            assert previous == len(flagged)
    print("PASS", families, "families", active, "active columns", gains, "exact updates")


if __name__ == "__main__":
    assert __debug__
    check()
