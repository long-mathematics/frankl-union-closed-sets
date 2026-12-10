"""Enumerate orbits of filters and pairs in the order 2+2+1^12."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, product
from math import factorial, prod

N = 16
BLOCKS = [(0, 2), (2, 2)] + [(i, 1) for i in range(4, 16)]
CENTERS = (1 << N) - 1 - 2 - 8


class Filters:
    def __init__(self, markers):
        groups = defaultdict(list)
        for start, size in BLOCKS:
            states = tuple((mask >> start) & ((1 << size)-1) for mask in markers)
            groups[size, states].append(start)
        self.groups = [(size, offsets) for (size, _), offsets in groups.items()]

    def canonical(self, mask):
        out = 0
        for size, offsets in self.groups:
            low_bits = (1 << size)-1
            states = sorted((mask >> j) & low_bits for j in offsets)
            out += sum(s << j for s, j in zip(states, offsets))
        return out

    def profiles(self):
        groups = []
        for size, offsets in self.groups:
            states = (0, 1, 3) if size == 2 else (0, 1)
            group = []
            for assigned in combinations_with_replacement(states, len(offsets)):
                mask = sum(s << j for s, j in zip(assigned, offsets))
                ways = factorial(len(offsets)) // prod(factorial(f) for f in Counter(assigned).values())
                group.append((mask, ways))
            groups.append(group)
        for choice in product(*groups):
            yield sum(mask for mask, _ in choice), prod(w for _, w in choice)


def ordered_signature(q, r):
    dimers = tuple(sorted(((q >> i) & 3, (r >> i) & 3) for i in (0, 2)))
    singles = tuple(sum(1 for i in range(4, 16) if ((q >> i) & 1, (r >> i) & 1) == (x,y))
                    for x, y in product(range(2), repeat=2))
    return dimers, singles


def signature(q, r):
    return min(ordered_signature(q, r), ordered_signature(r, q))


def pair_cases(absent=()):
    coarse = Filters([])
    cases = {}
    for q, _ in coarse.profiles():
        if q.bit_count() != 4 or (q & CENTERS).bit_count() < 3 or q in absent:
            continue
        for r, _ in Filters([q]).profiles():
            if r == q or r.bit_count() != 4 or (r & CENTERS).bit_count() < 3:
                continue
            if coarse.canonical(r) not in absent:
                cases.setdefault(signature(q, r), (q, r))
    return list(cases.values())


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--absent", nargs="*", type=int, default=())
    args = parser.parse_args()
    for q, r in pair_cases(args.absent):
        print(q, r, (q & r).bit_count())
