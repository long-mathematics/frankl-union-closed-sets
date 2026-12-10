#!/usr/bin/env python3
"""Exact one-exception bounds for a union-closed cell with ∅ and no singleton."""
from itertools import combinations

# Lower bounds for the maximum point degree at 1,...,10 distinct sets,
# allowing the empty set (Peng, Theorem 1.1, and Renaud, §4, p. 282).
LOWER_DEGREE = (0, 0, 1, 2, 2, 3, 4, 4, 4, 5, 6)


def union_closed(rows):
    support = set(rows)
    return all((a | b) in support for a, b in combinations(rows, 2))


def surviving_families(size, cap):
    """Enumerate normalized pairs (present, absent) at the excluded size."""
    assert LOWER_DEGREE[size] > cap
    for present_size in range(LOWER_DEGREE[size], min(size, 2 * cap)):
        # Adjoin zero to the projected present family. It was missing,
        # since otherwise the original family would contain the singleton.
        N = present_size + 1
        possible_maxima = range(LOWER_DEGREE[N], cap + 1)
        rank_bound = max((a + 1 - LOWER_DEGREE[N - a]
                          for a in possible_maxima), default=0)
        for rank in range(1, min(rank_bound, N - 1) + 1):
            top = (1 << rank) - 1
            for other in combinations(range(1, top), present_size - 1):
                present = (*other, top)
                if not union_closed(present):
                    continue
                columns = [tuple(s for s in present if s & (1 << i))
                           for i in range(rank)]
                if len(set(columns)) != rank or any(len(col) > cap for col in columns):
                    continue
                allowed_bits = sum(1 << i for i, col in enumerate(columns)
                                   if len(col) < cap)
                present_set = set(present)
                pool = [s for s in range(1, top + 1) if (s & ~allowed_bits) == 0
                        and all((s | b) in present_set for b in present)]
                for other_absent in combinations(pool, size - present_size - 1):
                    absent = (0, *other_absent)
                    if not union_closed(absent):
                        continue
                    degrees = [len(col) + sum(bool(s & (1 << i)) for s in absent)
                               for i, col in enumerate(columns)]
                    if max(degrees) <= cap:
                        yield present, absent


def certify_witnesses():
    # Three two-point blocks, then two three-point blocks and a four-point
    # block. In the latter constructions bit zero is the exceptional point.
    pair_blocks = [3, 12, 48]
    small = {0, 63, *(a | b for a, b in combinations(pair_blocks, 2))}
    groups = (0b00000001110, 0b00001110000, 0b11110000000)
    private = [1, 2, 3, 5, 6, 7]

    def lift(mask):
        return sum(block for i, block in enumerate(groups) if mask & (1 << i))

    medium = {0, lift(4), *(1 | lift(s) for s in private)}
    large = medium | {lift(5)}
    for cap, size, rows in ((3, 5, small), (4, 8, medium), (5, 9, large)):
        assert len(rows) == size and 0 in rows and union_closed(rows)
        assert min(s.bit_count() for s in rows if s) >= 4
        assert max(rows).bit_length() <= 11
        degrees = [sum(bool(s & (1 << i)) for s in rows) for i in range(11)]
        assert sum(degree > cap for degree in degrees) <= 1


if __name__ == "__main__":
    certify_witnesses()
    for cap, largest in ((3, 5), (4, 8), (5, 9)):
        assert next(surviving_families(largest + 1, cap), None) is None
        print(f"cap {cap}: upper bound {largest}, attained on at most 11 points")
