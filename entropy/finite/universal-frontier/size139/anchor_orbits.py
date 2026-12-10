"""Orbits of star filters under permutations preserving a specified triple."""
from collections import Counter
from itertools import combinations_with_replacement, groupby, product
from math import comb, factorial, prod


class Orbits:
    def __init__(self, parts, triple):
        block_types = []
        start = 0
        for size in parts:
            selected = (triple >> start) & ((1 << size) - 1)
            block_types.append((size, selected.bit_count()))
            start += size

        self.groups = []
        start = 0
        for (size, selected), blocks in groupby(block_types):
            copies = len(tuple(blocks))
            inside = max(selected - 1, 0)
            outside = size - 1 - inside
            states = [(0, 1)]
            for i in range(inside + 1):
                for j in range(outside + 1):
                    mask = 1 + (((1 << i) - 1) << 1) + (((1 << j) - 1) << (1 + inside))
                    states.append((mask, comb(inside, i) * comb(outside, j)))
            self.groups.append((size, copies, inside, start, sorted(states)))
            start += size * copies

    def profiles(self):
        groups = []
        for size, copies, inside, start, states in self.groups:
            options = []
            for choices in combinations_with_replacement(states, copies):
                mask = sum(s << (start + size*i) for i, (s, _) in enumerate(choices))
                count = factorial(copies) * prod(w for _, w in choices)
                count //= prod(factorial(k) for k in Counter(choices).values())
                options.append((mask, count))
            groups.append(options)
        for combination in product(*groups):
            yield sum(s for s, _ in combination), prod(w for _, w in combination)

    def representative(self, mask):
        result = 0
        for size, copies, inside, start, _ in self.groups:
            canonical = []
            for i in range(copies):
                block = (mask >> (start + size*i)) & ((1 << size) - 1)
                if not block & 1:
                    assert block == 0
                    canonical.append(0)
                    continue
                a = ((block >> 1) & ((1 << inside) - 1)).bit_count()
                b = (block >> (inside + 1)).bit_count()
                canonical.append(1 + (((1 << a) - 1) << 1) + (((1 << b) - 1) << (inside + 1)))
            result += sum(s << (start + size*i) for i, s in enumerate(sorted(canonical)))
        return result


def triple_placements(parts):
    centers = offset = 0
    for size in parts:
        centers |= 1 << offset
        offset += size
    return {mask: count for mask, count in Orbits(parts, 0).profiles()
            if mask.bit_count() == 3 and (mask & centers).bit_count() == 3}
