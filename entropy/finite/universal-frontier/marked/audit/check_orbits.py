"""Cross-check profile multiplicities, rank counts, and marked orbits."""
from collections import Counter
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from profiles import marked_masks, partitions, profiles


def signature(parts, mask):
    """Classify a filter by block sizes and by how many points it takes in each."""
    offset = 0
    blocks = []
    for size in parts:
        block = (mask >> offset) & ((1 << size) - 1)
        if block and not block & 1:
            return None
        blocks.append((size, block.bit_count()))
        offset += size
    return tuple(sorted(blocks))


def rank_counts(parts):
    polynomial = [1]
    for size in parts:
        # A nonempty filter of this star must contain its center.
        factor = [1] + [comb(size - 1, r - 1) for r in range(1, size + 1)]
        product = [0] * (len(polynomial) + size)
        for r, a in enumerate(polynomial):
            for k, b in enumerate(factor):
                product[r + k] += a * b
        polynomial = product
    return polynomial


def check(parts):
    n = sum(parts)
    marks = marked_masks(parts)
    assert len(set(marks)) == n + 1
    orbit = {}
    by_rank = [0] * (n + 1)
    for mask, multiplicity in profiles(parts):
        key = signature(parts, mask)
        assert key is not None and key not in orbit
        orbit[key] = multiplicity
        by_rank[mask.bit_count()] += multiplicity
    assert by_rank == rank_counts(parts)
    mark_counts = Counter(signature(parts, mask) for mask in marks)
    assert all(orbit[key] == count for key, count in mark_counts.items())

    if n <= 10:
        all_filters = {mask: key for mask in range(1 << n)
                       if (key := signature(parts, mask)) is not None}
        assert Counter(all_filters.values()) == orbit
        avoiding = set()
        for point in range(n):
            maximal = 0
            for mask in all_filters:
                if not mask & (1 << point):
                    maximal |= mask
            avoiding.add(maximal)
        assert avoiding | {(1 << n) - 1} == set(marks)


if __name__ == "__main__":
    for n in [*range(4, 11), 17, 18]:
        shapes = list(partitions(n, n - 3))
        for parts in shapes:
            check(parts)
        print(f"{n} points: {len(shapes)} shapes checked", flush=True)
