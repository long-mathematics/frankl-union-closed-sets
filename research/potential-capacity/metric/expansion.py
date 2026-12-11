"""Check both Taylor coefficients by interpolating exact metric determinants."""
from fractions import Fraction
from itertools import combinations
from math import factorial


def determinant(matrix):
    """Fraction-free elimination over the integers."""
    a = [row[:] for row in matrix]
    sign = divisor = 1
    for j in range(len(a)-1):
        if a[j][j] == 0:
            replacement = next((k for k in range(j+1, len(a)) if a[k][j]), None)
            if replacement is None:
                return 0
            a[j], a[replacement] = a[replacement], a[j]
            sign = -sign
        pivot = a[j][j]
        for k in range(j+1, len(a)):
            for l in range(j+1, len(a)):
                a[k][l] = (pivot*a[k][l]-a[k][j]*a[j][l])//divisor
        divisor = pivot
    return sign*a[-1][-1]


def polynomial(values):
    """Monomial coefficients from values at consecutive integers starting at zero."""
    coefficients = [Fraction(0)] * len(values)
    falling = [1]
    for j in range(len(values)):
        multiplier = Fraction(values[0], factorial(j))
        for k, c in enumerate(falling):
            coefficients[k] += multiplier*c
        falling = [v-j*w for v, w in zip([0]+falling, falling+[0])]
        values = [b-a for a, b in zip(values, values[1:])]
    return coefficients


def check(rows):
    active = [1 << j for j in range(3) if len({bool(s & (1 << j)) for s in rows}) > 1]
    def floor_avoiding(mask):
        available = [x for x in rows if not x & mask]
        if not available:
            return None
        result = 0
        for x in available:
            result |= x
        return result
    easy = {floor_avoiding(i) for i in active} | {None}
    pairs = sum(floor_avoiding(i | j) not in easy for i, j in combinations(active, 2))
    n = len(active)
    denom, residual = [], []
    for t in range(len(rows)*n+3):
        kernel = [[(1-t)**(s ^ u).bit_count() for u in rows] for s in rows]
        d = determinant(kernel)
        shifted = determinant([[v+1 for v in row] for row in kernel])
        denom.append(d)
        residual.append(4*shifted-(8+2*n*t+(n+pairs)*t*t)*d)
    # det(K+J)/det(K) = 1 + magnitude by the matrix determinant lemma.
    order = next(i for i, x in enumerate(polynomial(denom)) if x)
    assert all(x == 0 for x in polynomial(residual)[:order+3])
    return n, pairs


if __name__ == "__main__":
    total = 0
    pairs_seen = set()
    for mask in range(1, 256):
        rows = [s for s in range(8) if mask & (1 << s)]
        if all(s | u in rows for s in rows for u in rows):
            n, pair_count = check(rows)
            pairs_seen.add(pair_count)
            total += 1
    print(f"Exact second-order determinant expansions: {total} families, pair counts {sorted(pairs_seen)}.")
