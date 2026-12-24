"""Finite checks of the combinatorial constructions, using surrogate families."""
from itertools import product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def closed(rows):
    return all(a | b in rows for a in rows for b in rows)


def powers(rows, k):
    for parts in product(rows, repeat=k):
        yield sum(a << (2*i) for i, a in enumerate(parts))


def extensions(rows, r):
    # Include two chain points and allow a fresh point in the extension.
    whole = (1 << (2*r)) - 1
    masks = [3 << (2*i) for i in range(r)]
    family = set(powers(rows, r)) | {2*whole+1, 4*whole+3}
    assert closed(family)
    candidates = set(range(8*(whole+1))) - family
    for a in candidates:
        forced = {a | x for x in family} - family
        b = sum(a & v != v for v in masks)
        assert len(forced) >= 1 << max(b-1, 0)
        if len(forced) <= 2 and r >= 5:
            assert 2*sum(bool(a & (v//3)) for v in masks) > r
    return len(candidates)


def intervals(rows, k):
    h = len(rows)-1
    layers = {}
    for a in powers(rows, k):
        s = sum(1 << i for i in range(k) if a & (3 << (2*i)))
        layers.setdefault(s, []).append(a)
    start = 1 + h**k + (k-1)*h**(k-1)
    family = {0}
    checked = 0
    for s in sorted(set(layers)-{0}, key=int.bit_count, reverse=True):
        batch = sorted(layers[s], key=int.bit_count, reverse=True)
        assert len(batch) == h**s.bit_count()
        for a in batch:
            family.add(a)
            assert all(a | b in family for b in family)
            if len(family) < start and len(family) != 1 + h**k:
                continue
            checked += 1
            for j in range(2*k):
                # Worst case under the half-cap on complete nonempty layers.
                # Double the whole comparison to allow odd layer sizes.
                cost = 0
                for t, layer in layers.items():
                    if t & (1 << (j//2)):
                        used = len(family.intersection(layer))
                        cost += len(layer) if used == len(layer) else 2*used
                assert cost < len(family)
    assert checked == len(rows)**k-start+2
    return checked


if __name__ == "__main__":
    for rows in ((0, 3), (0, 1, 3), (0, 1, 2, 3)):
        assert closed(rows)
        print(rows, "extension candidates", sum(extensions(rows, r) for r in (3, 4, 5)))
        print(rows, "interval sizes", sum(intervals(rows, k) for k in (2, 3, 4)))
