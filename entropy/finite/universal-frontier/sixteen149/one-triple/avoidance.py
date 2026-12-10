"""Extra point-omission and triple-fiber cuts for undecided normalized orders."""
from model import ORDERS, TRIPLE, Orbits, center_mask, marked_masks


def rows(order):
    parts = ORDERS[order]
    group = Orbits(parts, TRIPLE)
    weights = dict(group.profiles())
    marks = set(marked_masks(parts))
    centers = center_mask(parts)
    active = {s for s in weights if 3 <= s.bit_count() <= 14 and s not in marks
              and (s & centers).bit_count() >= 3 and (s.bit_count() != 3 or s == TRIPLE)}
    disjoint = [s for s in active if not s & TRIPLE]
    assert all(s & TRIPLE for s in marks)
    yield [(("orbit", s), -1) for s in disjoint], -32
    for size, copies, _, start, _ in group.groups:
        centers = sum(1 << (start + size*i) for i in range(copies))
        leaves = centers * ((1 << size)-2)
        for mask in (centers, leaves):
            mask &= ~TRIPLE
            if mask:
                yield [(("orbit", s), -(mask & ~s).bit_count()) for s in disjoint], -14*mask.bit_count()

    # If an exterior base has k singleton traces, its fiber contains the union
    # of every pair. For k=0,1,2,3 these yield two lower supporting lines.
    for exterior in weights:
        if exterior & TRIPLE:
            continue
        masks = [group.representative(exterior | (((1 << h)-1) << 13)) for h in (1,2,3)]
        for coeffs in ((1,-1,-1),(2,-1,-3)):
            constant = 0
            terms = []
            for s,w in zip(masks,coeffs):
                if s in active:
                    terms.append((("orbit",s),w))
                elif s in marks:
                    constant += w * weights[s]
            yield terms, -constant
