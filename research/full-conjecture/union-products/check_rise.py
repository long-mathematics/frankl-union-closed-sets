"""Integer checks for the block rising map and constants in the linear bound."""
from itertools import permutations

if not __debug__:
    raise RuntimeError("Enable assertions")


def partitions(n):
    if not n:
        yield ()
        return
    b = 1 << (n-1)
    for P in partitions(n-1):
        yield P+(b,)
        for j, c in enumerate(P):
            yield P[:j]+(c | b,)+P[j+1:]


def families(n):
    for m in range(1, 1 << (1 << n)):
        F = {i for i in range(1 << n) if m >> i & 1}
        if all(x | y in F for x in F for y in F):
            yield F


def test(F, P):
    images = set()
    intervals = set()
    U = set()
    choices = [0]
    for b in P:
        choices.extend([x | b for x in choices])
    for x in F:
        u = x
        for b in P:
            t = u | b
            if not any(y & ~x and not y & ~t for y in F):
                u = t
        assert u not in images
        images.add(u)
        I = {x | z for z in choices if not z & ~u}
        changes = sum(bool(b & ~x and not b & ~u) for b in P)
        assert len(I) == 1 << changes
        assert not I & intervals
        intervals.update(I)
        U.update(x | z for z in choices)
    assert all(y | b in images for y in images for b in P)
    m = len(F)
    S = sum(bool(b & ~x) for x in F for b in P)
    # log2 |U| >= (log2 m)/2 + S/m.
    assert len(U)**(2*m) >= m**m*4**S


def constants():
    # h(531/1000)>997/1000, and log2(2n)/(2n)<6/1000 at n=1000.
    assert 1000**1000 > 2**997 * 531**531 * 469**469
    assert 2000 < 2**12
    assert 1095**530 > 2**69 * 1000**530
    assert 3743**530 > 2**1009 * 1000**530
    assert 1000**100 > 2**106 * 479**100
    assert 2095**1000 < 2**1067 * 1000**1000
    assert 4743**1000 < 2**2247 * 1000**1000
    # The small-x comparison of the two ratios.
    assert 1095*941 < 1060*1000


constants()
print("Threshold constants passed")
for n in range(1, 5):
    total = 0
    orders = [P for parts in partitions(n) for P in permutations(parts)]
    for F in families(n):
        for P in orders:
            test(F, P)
            total += 1
    print("Points", n, "ordered partitions", len(orders), "pairs checked", total)
print("PASS")
