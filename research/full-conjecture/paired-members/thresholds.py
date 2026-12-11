"""Lower bounds for the balance on a triple A and a disjoint k-set B."""
from functools import cache
from itertools import combinations_with_replacement


def closed(traces):
    return all((s | t) in traces for s in traces for t in traces)


TRACE_FAMILIES = [frozenset(s for s in range(1, 8) if mask & (1 << (s - 1)))
                  for mask in range(128)]
TRACE_FAMILIES = [f for f in TRACE_FAMILIES if not f or (7 in f and closed(f))]


@cache
def local_minimum(k, size, forced, singles):
    choices = []
    for family in TRACE_FAMILIES:
        if not forced <= family:
            continue
        single_mask = sum(s for s in (1, 2, 4) if s in family)
        if singles == 0 and single_mask.bit_count() >= 2:
            continue
        if singles > 0 and single_mask != singles:
            continue
        choices.append(sum(k * (s.bit_count() - 2) + size for s in family))
    assert choices
    return min(choices)


def bound(k, shapes):
    # 0 is a singleton on the right with at most one singleton on the left.
    full = (1 << k) - 1
    forced = {(0, 0)}
    for j, shape in enumerate(shapes):
        for left in (1, 2, 4):
            if shape & left:
                forced |= {(s | left, t | (1 << j)) for s, t in forced}
    forced.discard((0, 0))
    forced |= {(7, t) for _, t in forced}
    forced |= {(s, full) for s, _ in forced}
    by_trace = [set() for _ in range(full + 1)]
    for s, t in forced:
        by_trace[t].add(s)
    # At t=B, the (A,B) term belongs to the separately counted whole-block cells.
    weight = sum(k * (s.bit_count() - 1) for s in by_trace[full] if s != 7)
    for t in range(1, full):
        shape = shapes[t.bit_length() - 1] if t.bit_count() == 1 else -1
        weight += local_minimum(k, t.bit_count(), frozenset(by_trace[t]), shape)
    return weight


def verify_three_eight():
    # Construct by tags, indexed without materializing their very long bitstrings.
    # Full-row closure is checked separately for every layer and for their products.
    left, right = 7, 255 << 3
    base = frozenset((0, left, right, left | right))
    allowed = base | {a | (b << 3) for a in range(1, 8) for b in range(1, 256)}
    assert closed(allowed) and closed(base)
    from itertools import combinations
    from collections import Counter
    degrees = Counter()
    count = 0

    def add_rows(rows, repetitions):
        nonlocal count
        assert rows <= allowed and base <= rows and closed(rows)
        count += repetitions * len(rows)
        for v in range(11):
            degrees[v] += repetitions * sum(bool(s & (1 << v)) for s in rows)

    add_rows(base, 1)
    add_rows(allowed, 1)
    # Each right triple D supplies all nonempty subsets of D and arbitrary
    # nonempty A traces, then both whole-block saturations.
    for subset in combinations(range(8), 3):
        mask = sum(1 << v for v in subset)
        choices = [t for t in range(1, 256) if (t & mask) == t or t == 255]
        layer = base | {s | (t << 3) for s in range(1, 8) for t in choices}
        add_rows(layer, 16)
    # Opposite layers have just one partial left singleton and a full right block.
    # Counts below put both marked blocks strictly below half.
    for s in (1, 2, 4):
        add_rows(base | {s | right}, 6540)
    d = [degrees[v] for v in range(11)]
    print('3+8 tagged example:', count, 'rows; marked degrees', d)
    assert all(2 * x < count for x in d)


if __name__ == '__main__':
    for k in range(3, 8):
        values = [bound(k, shapes) for shapes in
                  combinations_with_replacement((0, 3, 5, 6, 7), k)]
        print(f"3+{k}: {len(values)} singleton cases, minimum lower bound {min(values)}")
        assert min(values) >= 0
    verify_three_eight()
