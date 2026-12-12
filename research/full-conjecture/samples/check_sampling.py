"""Exact arithmetic tests for the sampling reduction. No dependencies."""
from math import comb
from itertools import combinations

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def loss(m, t, a):
    b = m-a
    return (a+1)*comb(a, t)+(3*a-m+1)*comb(b, t)


def check_splits():
    count = 0
    for t in range(2, 11):
        for m in range(t, 2**t+1):
            a0 = (m+1)//2
            d = comb(m, t)
            seq = [loss(m, t, a) for a in range(a0, m)]
            for a, f in enumerate(seq, a0):
                assert f <= (2*a-m+1-m%2)*d
                if a+2 < m:
                    v = ((t+1)*comb(a+1, t-1)
                         +(3*a-m+1)*comb(m-a-2, t-2)
                         -6*comb(m-a-2, t-1))
                    assert seq[a-a0+2]-2*seq[a-a0+1]+f == v >= 0
                count += 1
    print("Splits through t=10:", count)


def check_trees():
    for h in range(3, 101):
        a = 2**(h-1)
        m = 2*a-1
        t = h-1
        mono = comb(a, t)+comb(a-1, t)
        assert a*mono > comb(m, t)
    print("Tree obstruction with one fewer sample: h=3 through 100")


def check_small():
    count = 0
    for mask in range(1, 1 << 16):
        f = [x for x in range(16) if (mask >> x) & 1]
        if len(f) < 2 or not all(x | y in f for x, y in combinations(f, 2)):
            continue
        d = [sum(bool(x & i) for x in f) for i in (1, 2, 4, 8)]
        score = sum(2*max(v for i, v in zip((1, 2, 4, 8), d) if (x ^ y) & i)
                    - len(f) for x, y in combinations(f, 2))
        assert score >= 0
        k = len({tuple(bool(x & i) for x in f) for i in (1, 2, 4, 8)
                 if 0 < sum(bool(x & i) for x in f) < len(f)})
        assert (score == 0) == (len(f) == 1 << k)
        count += 1
    print("Direct pair sums on four points, allowing unused points:", count)


check_splits()
check_trees()
check_small()
