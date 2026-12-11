"""Verify the Hamming magnitude formula on small join-closed families."""
from fractions import Fraction as Q


def floor_law(rows, n, p):
    """Enumerate all ambient Bernoulli inputs. Unassigned mass goes to the cemetery."""
    law = dict.fromkeys(rows, 0)
    for ambient in range(1 << n):
        inside = [r for r in rows if (r & ambient) == r]
        if inside:
            floor = 0
            for r in inside:
                floor |= r
            assert floor in law
            rank = ambient.bit_count()
            law[floor] += p**rank * (1-p)**(n-rank)
    return law


def equilibrium(rows, q):
    """Solve the defining weighting equations directly over the rationals."""
    matrix = [[q**(s ^ t).bit_count() for t in rows] + [1] for s in rows]
    for col in range(len(rows)):
        pivot = matrix[col][col]
        assert pivot > 0
        matrix[col] = [v/pivot for v in matrix[col]]
        for j, row in enumerate(matrix):
            if j != col:
                factor = row[col]
                matrix[j] = [v-factor*w for v, w in zip(row, matrix[col])]
    return [row[-1] for row in matrix]


def main():
    q = Q(1, 2)
    checked = 0
    for mask in range(1, 256):
        rows = [r for r in range(8) if mask & (1 << r)]
        if any(a | b not in rows for a in rows for b in rows):
            continue
        for scale in (q, Q(2, 3)):
            first = floor_law(rows, 3, scale)
            second = floor_law(rows, 3, scale**2)
            terms = [first[r]**2/second[r] for r in rows]
            assert all(0 < v <= 1 for v in terms)
            assert sum(terms) == sum(equilibrium(rows, scale))
        checked += 1
    print(f"Checked both scale parameters on {checked} nonempty union-closed families on three labelled points.")
    rows = [0, 7, 11, 13, 14, 15]
    weights = equilibrium(rows, q)
    assert weights == [Q(176, 243)] + [Q(140, 243)]*4 + [Q(-16, 81)]
    print(f"Four-coatom example: top weight {weights[-1]}, magnitude {sum(weights)}.")
    k, s = 3, 6
    top_old = (1 << k)-1
    flag = 1 << (k+s)
    lower = list(range(1 << k))
    upper = [top_old | (((1 << j)-1) << k) for j in range(s+1)]
    family = set(lower) | {x | flag for x in upper}
    columns = {frozenset(r for r in family if r & (1 << j)) for j in range(k+s+1)}
    assert len(columns) == k+s+1 and all(columns)
    assert all(a | b in family for a in family for b in family)
    lo, hi = (sum(equilibrium(part, q)) for part in (lower, upper))
    assert (lo, hi) == (Q(64, 27), 3)
    print(f"Chain/cube example: {len(upper)} of {len(family)} rows carry the flag; slice magnitudes {hi} and {lo}.")
    print("All exact checks passed.")


if __name__ == "__main__":
    main()
