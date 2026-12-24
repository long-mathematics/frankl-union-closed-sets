"""Independent local checks for the tight-family reduction. Python 3.10+."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random

rng = Random(20261223)


def orientation_checks():
    # 00,01,10,11 are encoded by 0,1,2,3.
    squares = ((0, 3), (1, 2))
    for x, y in product(squares, repeat=2):
        disagrees = sum((i | j) in (1, 2) for i, j in product(x, y))
        assert disagrees == (0 if x == y == (0, 3) else 2)
    for x, y, z in product(squares, repeat=3):
        assert sum((i | j | k) != 3 for i, j, k in product(x, y, z)) <= 2
    assert {(i - j) % 7 for i, j in product((0, 1, 3), repeat=2)} == set(range(7))


def toy(types, sizes):
    """Use one E square per pair, and test all nonempty subsets of array rows.

    These small arrays test the identities only. They need not have the large
    deviation properties proved for the full parameters.
    """
    q = len(types)
    t = 2 * q
    a = [[None] * t for _ in range(t)]
    for i, j in product(range(q), repeat=2):
        square = types[(j - i) % q]
        flip = rng.randrange(2)
        for r, c in product(range(2), repeat=2):
            a[2*i+r][2*j+c] = square[flip ^ r ^ c]
    for line in [*a, *zip(*a)]:
        assert Counter(line) == Counter(dict(enumerate(sizes))) + Counter({-1: 2})
    size = prod(sizes[s] for s in a[0] if s != -1)
    weights = [sum(i.bit_count() == 1 for i in row if i >= 0) for row in a]
    assert len(set(weights)) == 1
    for mask in range(1, 1 << t):
        rows = [a[j] for j in range(t) if mask >> j & 1]
        trace = []
        bound = 1
        for col in zip(*rows):
            y = 0
            for s in col:
                y |= max(0, s)
            trace.append(y)
            if max(col) >= 0:
                bound *= sizes[y]
        fibre_product = prod(sizes[i] for i in trace)
        assert bound <= fibre_product
        w = sum(i.bit_count() == 1 for i in trace)
        # Compare size and trace bound before taking logarithms.
        assert Q(size, fibre_product) == Q(sizes[0], sizes[1])**(w-weights[0]) / sizes[0]**2
    return (1 << t) - 1


def parameter_checks():
    # Integer sufficient conditions, with log(T) bounded above by ceil(log2 T).
    cases = 0
    for m in [*range(2, 513), *(2**i + j for i in (12, 30, 100, 500) for j in (-1, 0, 1))]:
        r = (m-1).bit_length()
        t = 14 * (2**16 * r * m + 1)
        q = t // 2
        l = t.bit_length()
        assert t > 10**6 and t >= 30000*m*l
        assert Q(1, 14)-Q(21, q) >= Q(1, 16)
        assert q >= 512*8*l
        assert (t-14) >= 8*8*m*l
        assert 2*(t-14) >= t
        assert t >= 64*14*m*l
        for d in range(1, (m-1)//2 + 1) if m <= 512 else (1, (m-1)//2):
            p = Q(d, m)
            n = (t-14)*p
            assert n.denominator == 1 and 5*n/4 >= t*p
            # Lower bound for ln((1-p)/p).
            lam = 1 if 4*d < m else 2*(1-2*p)
            assert n*lam/8 >= 14*l
            if 4*d >= m:
                assert n*lam/8 >= t*(1-2*p)/32
            cases += 1
        for d in range(1, (m-1)//4 + 1) if m <= 512 else (1, (m-1)//4):
            if m % 2:
                continue
            h = (t-14)*Q(d, m)
            assert h.denominator == 1 and h < (q-7)/2
            # Lower bound (w-v)/w for ln(w/v).
            assert Q(t, 32)*Q(m-4*d, m-2*d)-14*l >= Q(t, 64*m)
            cases += 1
    return cases


if __name__ == "__main__":
    orientation_checks()
    print("Pair and triple orientation laws and mod-7 differences pass.")
    e = (-1, -1)
    count = 0
    for _ in range(4):
        count += toy([e, (0, 1), (0, 1), (0, 0)], [4, 2])
        count += toy([e, (0, 3), (0, 3), (1, 2), (1, 2), (1, 2)], [2, 3, 3, 2])
    print(count, "toy row subsets pass exact balance and size checks.")
    print(parameter_checks(), "sampled integer fibre parameters pass.")
