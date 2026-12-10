"""Rule out a star order by exact weighted counts of possible residual rows."""
import argparse
from collections import Counter
from functools import cache
from itertools import product
from math import comb, prod
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "marked"))
from star_orders import marked_masks, partitions


@cache
def catalog(parts, triples):
    """Return multiplicities by occupied centers, after removing all known rows."""
    if not parts or tuple(parts) != tuple(sorted(parts, reverse=True)) or min(parts) < 1:
        raise ValueError("Expected a decreasing positive star partition")
    if triples < 0 or 3*triples > parts.count(1):
        raise ValueError("Expected disjoint triples on isolated points")
    types = tuple(Counter(parts).items())
    n = sum(parts)
    centers = []
    offset = 0
    for size, copies in types:
        centers.append(sum(1 << (offset+j*size) for j in range(copies)))
        offset += size * copies

    def occupancy(mask):
        return tuple((mask & axis).bit_count() for axis in centers)

    population = Counter()
    for support in product(*(range(copies+1) for _, copies in types)):
        k = sum(support)
        if k < 3:
            continue
        leaves = sum((size-1)*c for c, (size, _) in zip(support, types))
        copies = prod(comb(b, c) for c, (_, b) in zip(support, types))
        population[support] = copies * sum(comb(leaves, a-k)
                                            for a in range(max(k, 4), min(n-2, k+leaves)+1))

    marks = set(marked_masks(parts))
    blocks = [7 << (n-3*(i+1)) for i in range(triples)]
    unions = {sum(mask for mask, selected in zip(blocks, choice) if selected)
              for choice in product((False, True), repeat=triples)}
    forced = unions - marks - {0}
    for s in marks | forced:
        u = occupancy(s)
        if 4 <= s.bit_count() <= n-2 and sum(u) >= 3:
            population[u] -= 1
    if any(num < 0 for num in population.values()):
        raise ValueError("Forced rows exceeded the combinatorial catalogue")
    paid = tuple(sum((s & axis).bit_count() for s in forced) for axis in centers)
    return types, len(forced), paid, tuple((p, mult) for p, mult in population.items() if mult)


def eliminates(parts, m, triples):
    types, forced, paid, population = catalog(tuple(parts), triples)
    n = sum(parts)
    target = m - n - 2 - forced
    caps = [((m-1)//2-n)*copies - d for (_, copies), d in zip(types, paid)]
    if any(c < 0 for c in caps):
        return True
    # Small integer weights suffice. Every successful comparison is an exact
    # upper bound for the maximum number of distinct remaining family members.
    for palette in [(0, 1), (1, 2)]:
        for weights in product(palette, repeat=len(types)):
            capacity = sum(c*w for c, w in zip(caps, weights))
            counts = [0]*5
            for support, multiplicity in population:
                weight = sum(x*w for x, w in zip(support, weights))
                if weight < 5:
                    counts[weight] += multiplicity
            correction = seen = 0
            for h in range(1, 6):
                seen += counts[h-1]
                correction += seen
                if h*target > capacity + correction:
                    return True
    return False


def screen(n, m, triples):
    if not (16 <= n <= 21 and m in (141,143,145,147,149) and 0 <= triples <= n//3):
        raise ValueError("Expected a normalized sub-151 frontier case")
    orders = list(partitions(n, n-3))
    eligible = [i for i, shape in enumerate(orders) if max(shape) <= n-8 and shape.count(1) >= 3*triples]
    excluded = [i for i in eligible if eliminates(orders[i], m, triples)]
    return eligible, excluded


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("points", type=int)
    parser.add_argument("members", type=int)
    parser.add_argument("triples", type=int)
    args = parser.parse_args()
    eligible, excluded = screen(args.points, args.members, args.triples)
    print(f"Exact weighted packing excludes {len(excluded)} of {len(eligible)} eligible orders.")
    print("Excluded indices:", *excluded)
