"""Integer partitions, marked members and orbit populations of a star order."""
from collections import Counter
from itertools import combinations_with_replacement, groupby, product
from math import comb, factorial


def partitions(n, maximum):
    if n == 0:
        yield ()
    for k in range(min(n, maximum), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def center_mask(parts):
    mask = offset = 0
    for size in parts:
        mask |= 1 << offset
        offset += size
    return mask


def marked_masks(parts):
    n = sum(parts)
    top = (1 << n) - 1
    marks = [top]
    offset = 0
    for size in parts:
        marks.append(top ^ (((1 << size) - 1) << offset))
        marks.extend(top ^ (1 << bit) for bit in range(offset + 1, offset + size))
        offset += size
    return marks


def profiles(parts):
    groups = []
    for k, copies in groupby(parts):
        count = len(tuple(copies))
        states = []
        for configuration in combinations_with_replacement(range(k + 1), count):
            orbit = factorial(count)
            for state, repeat in Counter(configuration).items():
                orbit //= factorial(repeat)
            mask = 0
            for i, state in enumerate(configuration):
                if state:
                    mask |= ((1 << state) - 1) << (i * k)
                    orbit *= comb(k - 1, state - 1)
            states.append((mask, orbit))
        groups.append((k * count, states))
    for combination in product(*(states for _, states in groups)):
        mask = off = 0
        weight = 1
        for (length, _), (s, size) in zip(groups, combination):
            mask |= s << off
            off += length
            weight *= size
        yield mask, weight
