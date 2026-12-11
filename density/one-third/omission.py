"""Count rows of the omission example from its finite factors and free bits."""
from fractions import Fraction
from math import comb

BASE = {0, 1, 2, 3, 7, 11, 12, 13, 14, 15, 17, 18, 19, 21, 23, 27, 29, 30, 31}
FACTOR = {0, 3, 6, 7, 11, 12, 13, 14, 15}
BASE_BITS, FACTOR_BITS, FREE_BITS = 5, 4, 11
PREFIX_BITS = BASE_BITS + FACTOR_BITS
N = PREFIX_BITS + FREE_BITS
PREFIX_MASK = (1 << PREFIX_BITS) - 1


def count_rows(forced_zero=0, forced_one=0):
    assert not (forced_zero & forced_one)
    required_prefix = forced_one & PREFIX_MASK
    required_tail_size = (forced_one >> PREFIX_BITS).bit_count()
    free_count = FREE_BITS - ((forced_zero | forced_one) >> PREFIX_BITS).bit_count()
    total = 0
    for a in BASE:
        for b in FACTOR:
            prefix = a | (b << BASE_BITS)
            if prefix & forced_zero or prefix & required_prefix != required_prefix:
                continue
            fixed_size = prefix.bit_count() + required_tail_size
            for extra in range(free_count + 1):
                if fixed_size + extra not in (1, 2):
                    total += comb(free_count, extra)
    return total


if __name__ == "__main__":
    for bits, family in [(BASE_BITS, BASE), (FACTOR_BITS, FACTOR)]:
        assert all((a | b) in family for a in family for b in family)
        top = (1 << bits) - 1
        assert top in family and all((top ^ (1 << i)) in family for i in range(bits))
    size = count_rows()
    degrees = [count_rows(forced_one=1 << i) for i in range(N)]
    assert 3 * size > 1 << N and 48 * size < 17 * (1 << N)
    assert [i for i, d in enumerate(degrees) if 2 * d < size] == [3, 4]
    assert (size, degrees[3], degrees[4]) == (350111, 165887, 165886)
    print(f"{N} points, {size} rows, cube density {Fraction(size, 1 << N)}.")
    for i, j in [(3, 4), (4, 3)]:
        section = count_rows(forced_zero=1 << i)
        degree = count_rows(forced_zero=1 << i, forced_one=1 << j)
        assert 2 * degree > section
        print(f"Omitting {i}, point {j} occurs in {degree} of {section} rows.")
