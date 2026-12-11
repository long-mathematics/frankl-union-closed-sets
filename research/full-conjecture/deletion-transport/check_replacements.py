"""Verify the replacements for three tight points with 18 to 32 missing traces."""
import gzip
from collections import Counter
from functools import cache
from itertools import permutations, product
import json
from pathlib import Path


if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def traces(mask):
    return tuple(i for i in range(8) if mask >> i & 1)


@cache
def imbalance(mask, bit):
    return sum(1 if x & bit else -1 for x in traces(mask))


@cache
def unions(a, b):
    return sum(1 << c for c in {x | y for x in traces(a) for y in traces(b)})


def allowed(mask):
    L = traces(mask)
    return all(x | y & bit in L for x, y in product(L, L) for bit in (1, 2, 4))


MASKS = [l for l in range(1, 255) if allowed(l)]
BITS = list(permutations([1, 2, 4]))
RENAME = [{l: sum(1 << sum(p[i] for i in range(3) if x >> i & 1)
                  for x in traces(l)) for l in MASKS} for p in BITS]


def profiles(cost, start=0, labels=(), totals=(0, 0, 0)):
    if cost == 0:
        if totals == (0, 0, 0):
            if all(any(not (max(traces(l)) & b) for l in labels) for b in (1, 2, 4)):
                yield min(tuple(sorted(r[l] for l in labels)) for r in RENAME)
        return
    for idx in range(start, len(MASKS)):
        l = MASKS[idx]
        remaining = cost - (8 - l.bit_count())
        if remaining < 0:
            continue
        sums = tuple(t + imbalance(l, b) for t, b in zip(totals, (1, 2, 4)))
        if all(abs(t) <= remaining for t in sums):
            yield from profiles(remaining, idx, labels+(l,), sums)


def check(labels, parity, R, new, W):
    assert R in (1, 2, 4) and len(new) == len(labels)
    assert all(0 <= c < 1 << R for c in new)
    for b in (1, 2):
        if b < R:
            assert sum(imbalance(c, b) for c in new) <= 0

    # The sentinel is the type of every nonempty full base.
    old = labels + (255,)
    repl = new + ((1 << R)-1,)
    for h, target in enumerate(labels):
        possible = [i for i, l in enumerate(old) if i <= h or l != target]
        for i, j in product(possible, repeat=2):
            if i == j and i != h and old[i] != 255:
                continue
            if unions(old[i], old[j]) & ~target == 0:
                assert unions(repl[i], repl[j]) & ~repl[h] == 0

    # For each incidence pattern record the missing mass with +/- signs.
    sums = {(0, 0)}
    for l, c in zip(labels, new):
        w, v = 8-l.bit_count(), R-c.bit_count()
        sums = {(a+sgn*w, b+sgn*v) for a, b in sums for sgn in (-1, 1)}
    for a, b in sums:
        u = (a-2)//8
        if u % 2 == parity:
            u -= 1
        assert 8*u+2 <= a < 8*(u+2)+2
        assert R*u <= b

    assert W < 150 and len(labels) < (150+W)/8


def pair_supported(labels):
    for m in labels:
        for x, y in ((1, 2), (1, 4), (2, 4)):
            if x | y in traces(m) and x not in traces(m) and y not in traces(m):
                if not any(x in traces(a) and y in traces(b)
                           and unions(a, b) & ~m == 0
                           for i, a in enumerate(labels)
                           for j, b in enumerate(labels) if i != j):
                    return False
    return True


def main():
    certs = {}
    with gzip.open(Path(__file__).with_name("replacements.jsonl.gz"), "rt") as f:
        for line in f:
            labels, parity, R, new = json.loads(line)
            key = (tuple(labels), parity)
            assert key not in certs
            certs[key] = (R, tuple(new))
    counts = Counter()
    pending = {}
    print("Allowed defective fibre masks", len(MASKS))
    for W in range(18, 34, 2):
        cases = sorted(set(profiles(W)))
        cnt = Counter()
        for labels in cases:
            for parity in (0, 1):
                if W == 32 and (labels, parity) not in certs:
                    if pair_supported(labels):
                        pending.setdefault(labels, []).append(parity)
                    continue
                R, new = certs.pop((labels, parity))
                check(labels, parity, R, new, W)
                cnt[R] += 1
        counts.update(cnt)
        print("W", W, "profiles", len(cases), "using 0, 1, 2 flags", cnt[1], cnt[2], cnt[4])
    assert not certs
    print("Passed", sum(counts.values()), "replacement checks")
    assert all(254 in l and sum(max(traces(t)) < 7 for t in l) == 5 for l in pending)
    print("W=32 unresolved profiles and allowed parities of q")
    for labels, parities in pending.items():
        print(labels, parities)


if __name__ == "__main__":
    main()
