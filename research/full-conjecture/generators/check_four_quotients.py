"""Check marked abundance for P1, D2 and P2 with four further generators."""

from itertools import combinations_with_replacement


def exterior_partitions():
    # Selections belong to the same cell if they have the same exterior union.
    partitions = {(tuple(range(16)),)}
    for signature in range(1, 16):
        refined = set()
        for partition in partitions:
            groups = []
            for cell in partition:
                hit = tuple(i for i in cell if i & signature)
                miss = tuple(i for i in cell if not i & signature)
                if hit:
                    groups.append(hit)
                if miss:
                    groups.append(miss)
            refined.add(tuple(sorted(groups)))
        # Both absence and presence of this signature are possible.
        partitions.update(refined)
    if len(partitions) != 2480:
        raise ValueError("Exterior partition count differs from 2,480")
    return sorted(partitions)


def unions(masks):
    """Return the union for each selection, indexed by its bit mask."""
    result = [0]
    for mask in masks:
        result += [x | mask for x in result]
    return result


def has_abundant_pair(edges, masks, points):
    for edge in edges:
        intersections = {edge & generator for generator in (*edges, *masks)}
        # Missing a singleton trace means the complementary pair meets every
        # generator that hits edge. Adjoining edge gives the injection.
        if any(bit & edge and bit not in intersections for bit in points):
            return True
    return False


def check(edges, partitions):
    n = max(edges).bit_length()
    points = [1 << i for i in range(n)]
    traces = range(1 << n)
    bases = set(unions(edges))
    # Each bit position denotes an internal trace. Deduplicate before summing.
    translated = [sum(1 << y for y in {x | t for x in bases}) for t in traces]
    incidence = [sum(1 << x for x in traces if x & bit) for bit in points]
    cells = sorted({cell for partition in partitions for cell in partition})
    indices = {cell: i for i, cell in enumerate(cells)}
    indexed = [tuple(indices[cell] for cell in part) for part in partitions]

    surviving = 0
    for masks in combinations_with_replacement(traces, 4):
        if has_abundant_pair(edges, masks, points):
            continue
        surviving += 1
        by_selection = [translated[t] for t in unions(masks)]
        balances = []
        for cell in cells:
            fibre = 0
            for selection in cell:
                fibre |= by_selection[selection]
            size = fibre.bit_count()
            balances.append(tuple(2 * (fibre & hits).bit_count() - size for hits in incidence))
        for partition in indexed:
            if all(sum(balances[j][k] for j in partition) < 0 for k in range(n)):
                raise ValueError(("All marked points deficient", edges, masks, partition))
    return surviving


if __name__ == "__main__":
    partitions = exterior_partitions()
    print("Realizable exterior partitions:", len(partitions))
    for name, edges in [("P1", (7,)), ("D2", (7, 11)), ("P2", (7, 28))]:
        count = check(edges, partitions)
        print(name, count, "sorted trace tuples after the two-point test,",
              count * len(partitions), "tuple/partition pairs, 0 deficient")
