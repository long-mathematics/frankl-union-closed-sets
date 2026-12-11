"""Independent direct checks of examples and the rectangular fibre formula."""

from itertools import product


def joins(generators):
    family = {0}
    for generator in generators:
        family |= {x | generator for x in family}
    return family


def mask(labels):
    return sum(1 << (ord(c) - ord("a")) for c in labels)


def degree_list(family, points):
    return [sum(bool(x & (1 << i)) for x in family) for i in range(points)]


def verify_closed(family):
    assert all(x | y in family for x in family for y in family)


def witnesses():
    # Van der Hout and Roos, Figure 1, with generators recovered from its rows.
    family = joins(map(mask, ("abc", "deg", "dfg", "efg", "adeg", "bdfg", "cefg")))
    verify_closed(family)
    degrees = degree_list(family, 7)
    assert len(family) == 19 and degrees == [9, 9, 9, 14, 14, 14, 17]
    print("Published isolated-triple example:", len(family), degrees)

    # Twenty-two tags. Two different co-singleton tags unite to the full tag.
    missing_points = [0] * 8 + [1] * 8 + [2] * 3 + [3] * 3
    full_tag = ((1 << len(missing_points)) - 1) << 4
    generators = [mask("abc"), mask("abd"), full_tag]
    generators += [full_tag | (1 << v) for v in range(4)]
    for tag_id, v in enumerate(missing_points):
        tag = full_tag ^ (1 << (tag_id + 4))
        generators += [tag] + [tag | (1 << j) for j in range(4) if j != v]
    family = joins(generators)
    verify_closed(family)
    degrees = degree_list(family, 4)
    assert len(family) == 256 and degrees == [127] * 4
    assert {g & 15 for g in generators[2:]} == {0, 1, 2, 4, 8}
    print("Four-trace intersecting-triple example:", len(family), degrees)


def rectangular_fibres():
    tested = 0
    for r, s in product(range(1, 5), range(1, 4)):
        row_generators = [((1 << s) - 1) << (s * i) for i in range(r)]
        column_generators = [sum(1 << (s * i + j) for i in range(r)) for j in range(s)]
        row_unions = joins(row_generators)
        column_sets = [sum(c for j, c in enumerate(column_generators) if b & (1 << j))
                       for b in range(1 << s)]
        full = (1 << s) - 1
        for chosen in range(1, 1 << (1 << s)):
            selected = [j for j in range(1 << s) if chosen & (1 << j)]
            family = {a | column_sets[j] for a in row_unions for j in selected}
            proper = [j for j in selected if j != full]
            assert len(family) == len(proper) * ((1 << r) - 1) + 1
            degrees = degree_list(family, r * s)
            surplus = (1 << r) * sum(j.bit_count() for j in proper) - s * (len(proper) - 1)
            for i in range(r):
                assert 2 * sum(degrees[i*s:(i+1)*s]) - s * len(family) == surplus
            if 1 << r >= s:
                assert surplus >= 0
            tested += 1
    print("Direct rectangular fibre checks:", tested)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    witnesses()
    rectangular_fibres()
