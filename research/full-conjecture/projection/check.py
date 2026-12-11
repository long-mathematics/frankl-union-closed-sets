"""Exact finite checks for the projection and union-product note (Python 3.10+)."""
from collections import Counter
from itertools import combinations, product


def require(test, message):
    if not test:
        raise ValueError(message)


def closed(rows):
    return all(a | b in rows for a, b in combinations(rows, 2))


def abundant(rows, n):
    return {j for j in range(n) if 2 * sum(bool(a & (1 << j)) for a in rows) >= len(rows)}


def small_products():
    pairs = exact_two = 0
    for n in range(2, 5):
        top = (1 << n) - 1
        for mask in range(1 << (top - 1)):
            rows = {0, top} | {x for x in range(1, top) if mask & (1 << (x - 1))}
            if not closed(rows):
                continue
            reducible = {a | b for a, b in combinations(rows, 2) if a != (a | b) != b}
            basis = rows - reducible - {0}
            half = abundant(rows, n)
            for i, j in combinations(range(n), 2):
                pair = (1 << i) | (1 << j)
                left, right, both = [{a for a in rows if a & pair == pat}
                                     for pat in (1 << i, 1 << j, pair)]
                if len(rows) >= 4 and half == {i, j} and 2*(len(left)+len(both)) == 2*(len(right)+len(both)) == len(rows):
                    require(not both & basis, "Common basis row at exactly two half-frequency points")
                    exact_two += 1
                if both & basis:
                    continue
                require({a | b for a in left for b in right} == both, "Union-product identity")
                ranks = Counter(a.bit_count() for a in both)
                for k, count in ranks.items():
                    capacity = sum(max(a.bit_count(), b.bit_count()) < k <= a.bit_count()+b.bit_count()
                                   for a in left for b in right)
                    require(count <= capacity, "Rank-resolved product inequality")
                pairs += 1
    print(f"Union products and rank capacities through four points: {pairs} pairs, {exact_two} exact-two cases.")


def check_flag(copies, edge_count, extra_fibre):
    triple, exterior = 7, 120
    base = {0, triple} | {exterior | trace for trace in range(8)}
    for j in range(3):
        t = exterior ^ (1 << (3+j))
        base.update((t, t | (1 << j), t | triple))
    if extra_fibre:
        t = exterior ^ 64
        base.update((t, t | triple))
    n = 7 * copies
    flag = 1 << n
    projected = {sum(a << (7*j) for j, a in enumerate(blocks))
                 for blocks in product(base, repeat=copies)}
    def marked_union(mask):
        return sum(7 << (7*j) for j in range(copies) if mask & (1 << j))
    unflagged = {0} | {marked_union(mask) for mask in range((1 << copies)-edge_count, 1 << copies)}
    family = unflagged | {flag | a for a in projected if a}
    lower = {a for a in family if not a & flag}
    upper = {a ^ flag for a in family if a & flag}
    require(closed(base) and closed(unflagged), "Factor or unflagged family is not closed")
    require(lower | upper == projected and lower & upper == unflagged - {0}, "Wrong fibre identities")
    require(len(family) == len(base)**copies + edge_count, "Wrong family size")
    large, small = abundant(lower | upper, n), abundant(lower & upper, n)
    require(large and small and large.isdisjoint(small), "A common witness exists")
    require(min(a.bit_count() for a in family if a) == 3, "Wrong minimum nonempty size")
    edges = [sum(not a & (1 << j) and (a | (1 << j)) in family for a in family)
             for j in range(n+1)]
    if extra_fibre and copies >= 2:
        require(min(edges) >= min(edge_count, 5), "An empty or sparse edge direction")
    if copies == 1:
        require(closed(family), "Full closure failed on the small example")
    print(f"Copies={copies}, flag edges={edge_count}, rows={len(family)}, "
          f"abundant projection/base columns={len(large)}/{len(small)}, "
          f"minimum edges in any direction={min(edges)}.")


def local_size_bound():
    # Each occupied fibre on a triple contains the full trace.
    excesses = []
    for mask in range(1 << 7):
        rows = {7} | {j for j in range(7) if mask & (1 << j)}
        if closed(rows):
            excesses.append(3*sum(a.bit_count() for a in rows) - 4*len(rows))
    require(min(excesses) == 0, "Lower bound for triple fibres")
    require(3*3 - 4*2 == 1 and 3*12 - 4*8 == 4, "Two forced fibre excesses")
    require(all(9*((m-1)//2) < 4*m+5 for m in range(1, 19)), "Threshold 19")


if __name__ == "__main__":
    small_products()
    local_size_bound()
    for params in [(1, 1, False), (2, 3, True), (3, 5, True), (3, 7, True)]:
        check_flag(*params)
