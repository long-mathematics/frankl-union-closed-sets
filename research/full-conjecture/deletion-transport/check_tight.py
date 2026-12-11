"""Exhaustive checks of the local identities in tight.md. No minimality assumed."""
from collections import defaultdict
from itertools import combinations

if not __debug__:
    raise RuntimeError("Enable assertions")


def bits(mask):
    return [1 << i for i in range(mask.bit_length()) if mask >> i & 1]


def irreducibles(f):
    return f - {0} - {a | b for a, b in combinations(f, 2) if a | b not in (a, b)}


def check_lift(f, n, k):
    # Start from the nonempty rows. The input need not fail Frankl.
    marks = ((1 << k) - 1) << n
    out = {0} | {a | (j << n) for a in f - {0} for j in range(1 << k)}
    assert len(out) == 1 + (len(f)-1) * (1 << k)
    for x in bits(max(out)):
        expected = ((len(out)-1)//2 if x & marks
                    else (1 << k)*sum(bool(a & x) for a in f))
        assert sum(bool(b & x) for b in out) == expected
    # Exhibit the decomposition directly for each row with multiple marks.
    for b in out:
        indices = bits(b & marks)
        if len(indices) >= 2:
            a, c = b ^ indices[0], b ^ indices[1]
            assert a in out and c in out and a | c == b


def check_projection(f, t, basis):
    fibres = defaultdict(set)
    for a in f:
        fibres[a & ~t].add(a & t)
    assert fibres[0] == {0}
    scale = 1 << t.bit_count()
    w = {b: scale - len(L) for b, L in fibres.items() if b}
    total = sum(w.values())
    assert total == scale*(len(fibres)-1) + 1 - len(f)
    for x in bits(max(f) & ~t):
        wx = sum(v for b, v in w.items() if b & x)
        excess = 2*sum(bool(b & x) for b in fibres) - len(fibres)
        slack2 = len(f)-1-2*sum(bool(b & x) for b in f)
        assert 2*wx-total == scale*(1+excess)+slack2
    for i in bits(t):
        missed = sum(scale//2-sum(bool(a & i) for a in fibres[b]) for b in w)
        assert 2*missed-total == len(f)-1-2*sum(bool(a & i) for a in f)
    if any((a & t).bit_count() > 1 for a in basis):
        return 0
    for b, L in fibres.items():
        u = max(L)
        assert all(u & v == v for v in L)
        assert all(v | i in L for v in L for i in bits(u))
        assert all(u & max(M) == u for c, M in fibres.items() if b & c == b)
    return 1


families = projections = upward = 0
for n in range(1, 5):
    top = (1 << n)-1
    for mask in range(1 << (top-1)):
        f = {0, top} | {i for i in range(1, top) if mask >> (i-1) & 1}
        if any(a | b not in f for a, b in combinations(f, 2)):
            continue
        families += 1
        check_lift(f, n, 3)
        basis = irreducibles(f)
        for t in range(1, top):
            if any(a and a & t == a for a in f):
                continue
            projections += 1
            upward += check_projection(f, t, basis)
assert families == 2321
print("Three-mark lifts checked:", families)
print("Projection identities checked:", projections)
print("Upward-closed trace cases checked:", upward)
