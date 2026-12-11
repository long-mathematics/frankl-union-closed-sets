"""Four trace-mask bounds on connected subsystems of two or three triples."""
from itertools import combinations, permutations
from isolated import closed_selections, joins, local_fibres


def basis(masks):
    result = []
    for x in sorted(set(masks)):
        lower = 0
        for y in masks:
            if y != x and y | x == x:
                lower |= y
        if lower != x:
            result.append(x)
    return result


def excluded_on_subpair(edges, masks):
    for e,f in combinations(edges,2):
        if not (e & f):
            continue
        ground = e | f
        projected = [s & ground for s in edges if s not in (e,f)]
        projected.extend(s & ground for s in masks)
        local = basis(projected)
        if ground.bit_count() == 5 and len(local) <= 4:
            return True
        if ground.bit_count() == 4 and len(local) <= 4:
            if len(local)<4 or any(t.bit_count()!=1 for t in local):
                return True
    return False


def verify(n, edges, closed):
    maps = []
    for permutation in permutations(range(n)):
        image = [sum(1 << permutation[j] for j in range(n) if x & (1 << j))
                 for x in range(1 << n)]
        if {image[e] for e in edges} == set(edges):
            maps.append(image)
    base = joins(edges)
    points = [sum(1 << x for x in range(1 << n) if x & (1 << j)) for j in range(n)]
    weights = [tuple(int(j in s) for j in range(n)) for k in (1,2)
               for s in combinations(range(n),k)]
    if n == 6:
        weights = [tuple(int(bits & (1<<j) != 0) for j in range(n)) for bits in range(1,1<<n)]
    if n == 5:
        weights.extend(((3,3,2,4,4),(4,4,2,3,3)))
    counts = [0,0,0]
    remaining = []
    for masks in combinations(range(1,1 << n),4):
        if any(tuple(sorted(a[x] for x in masks)) < masks for a in maps):
            continue
        counts[0] += 1
        if len(basis(masks)) != 4:
            continue
        # Two-neighbor shortcut: some singleton intersection on a given
        # internal triple is absent among all tested masks and edges.
        if any(any(all((s&e) != (1 << j) for s in edges+masks)
                   for j in range(n) if e & (1 << j)) for e in edges):
            continue
        if n == 6 and excluded_on_subpair(edges,masks):
            continue
        counts[1] += 1
        rows = local_fibres(base,masks,closed)
        imbalance = [tuple(2*(h&p).bit_count()-h.bit_count() for p in points)
                     for h in rows]
        if any(all(sum(w*d for w,d in zip(weight,row)) >= 0 for row in imbalance)
               for weight in weights):
            counts[2] += 1
        else:
            remaining.append(masks)
    assert remaining == ([(1,2,4,8)] if n==4 else [])
    print(f"{n}-point subsystem, canonical / explicit / certified:", *counts,
          "remaining:", remaining)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    closed = closed_selections()
    verify(4,(7,11),closed)
    verify(5,(7,28),closed)
    verify(6,(7,11,52),closed)
