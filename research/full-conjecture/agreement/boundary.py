"""Replay the trace replacement certificates without a search solver."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, product
from pathlib import Path
import gzip
import json


def require(condition):
    if not condition:
        raise ValueError("failed boundary certificate")


@cache
def rows(mask):
    return tuple(t for t in range(8) if mask & (1 << t))


@cache
def join(a, b):
    return sum(1 << t for t in {i | j for i in rows(a) for j in rows(b)})


bits = (1, 2, 4)


def contribution(mask):
    r = rows(mask)
    available = 0
    for t in r:
        available |= t
    if any((t | j) not in r for j in bits if j & available for t in r):
        return None
    return tuple(sum((t ^ j) not in r and bool(t & j) == side for t in r)
                 for j in bits for side in (False, True))


costs = {m: c for m in range(1, 255) if (c := contribution(m)) is not None}
require(min(map(sum, costs.values())) == 3)


def enumerate_profiles(residual, masks, start=0, prefix=()):
    if not any(residual):
        yield prefix
        return
    for i in range(start, len(masks)):
        m = masks[i]
        new = tuple(x-y for x, y in zip(residual, costs[m]))
        if min(new) >= 0:
            yield from enumerate_profiles(new, masks, i, prefix+(m,))


def supported(labels):
    for target in labels:
        r = rows(target)
        for a, b in ((1, 2), (1, 4), (2, 4)):
            if (a | b) in r and a not in r and b not in r:
                if not any(i != j and a in rows(x) and b in rows(y)
                           and not (join(x, y) & ~target)
                           for i, x in enumerate(labels) for j, y in enumerate(labels)):
                    return False
    return True


def verify(labels, parity, R, new, equal=(), unequal=()):
    require(R in (1, 2, 4) and len(new) == len(labels))
    require(all(0 <= m < 1 << R for m in new))
    for bit in bits:
        if bit < R:
            require(sum(1 if t & bit else -1 for m in new for t in rows(m)) <= 0)

    # One sentinel for all original full bases.
    old = labels + (255,)
    repl = new + ((1 << R)-1,)
    for k, target in enumerate(labels):
        possible = [i for i, x in enumerate(old) if x != target or i <= k]
        for i, j in combinations_with_replacement(possible, 2):
            if i == j and i != k and old[i] != 255:
                continue
            if (i, j, k) in unequal:
                continue
            if join(old[i], old[j]) & ~target == 0:
                require(join(repl[i], repl[j]) & ~new[k] == 0)

    # f is the signed sum on full nonempty bases only.
    sizes = [(x.bit_count(), y.bit_count()) for x, y in zip(labels, new)]
    for eps in product((-1, 1), repeat=len(labels)):
        if any(max(eps[i], eps[j]) != eps[k] for i, j, k in equal):
            continue
        old_sum = sum(s*x for s, (x, _) in zip(eps, sizes))
        new_sum = sum(s*y for s, (_, y) in zip(eps, sizes))
        f = (-2-old_sum)//8
        f -= (f - parity + 1 + len(labels)) % 2
        require(-18 < 8*f+old_sum <= -2)
        require(R*f+new_sum <= 0)


if __name__ == "__main__":
    certs = {}
    with gzip.open(Path(__file__).with_name("boundary.jsonl.gz"), "rt") as source:
        for line in source:
            old, parity, R, new = json.loads(line)
            key = tuple(sorted(old)), parity
            require(key not in certs)
            certs[key] = tuple(old), R, tuple(new)

    totals = Counter()
    for d in combinations_with_replacement(range(6, 17, 2), 3):
        if sum(d) > 28:
            continue
        masks = [m for m in costs if all(x != 6 or m.bit_count() == 1 or
                                       any(t & j for t in rows(m)) for j, x in zip(bits, d))]
        counts = Counter()
        for ls in enumerate_profiles(tuple(x//2 for x in d for _ in range(2)), masks):
            if not supported(ls):
                continue
            for parity in (0, 1):
                old, R, new = certs.pop((ls, parity))
                verify(old, parity, R, new)
                counts[R] += 1
        print(d, *(counts[r] for r in (1, 2, 4)))
        totals.update(counts)
    require(not certs)
    print("Verified", sum(totals.values()), "certificates")
