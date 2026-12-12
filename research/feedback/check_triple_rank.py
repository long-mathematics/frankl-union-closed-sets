"""Rational checks for triple-rank.md. Run in Python 3.10+ with assertions."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")

# Verify the affine trace costs, including the seven-trace exception.
cases = exceptional = 0
for mask in range(128, 256):
    traces = [a for a in range(8) if mask >> a & 1]
    if not all((a | b) in traces for a, b in product(traces, repeat=2)):
        continue
    cases += 1
    w = len(traces)
    W = sum(2*a.bit_count()-3 for a in traces)
    pure = 0 in traces
    for sign in (1, -1):
        assert 21*W+(8*sign-1)*w >= (-72 if pure and sign < 0 else 0)
    for z in (0, F(1, 2), 1, F(13, 14)):
        a = 7*W+3*w*(1-2*z)
        b = 2*W+w*(1-2*z)
        if pure:
            assert a >= -24
            assert b >= -8
            if z <= F(1, 2):
                assert a >= 2-18*z
                assert b >= 1-6*z
            if w == 8:
                assert a-(2-18*z) == 22-30*z
        else:
            assert a >= 0
            if b < 0:
                assert z > F(13, 14) and w == 7
                exceptional += 1
assert exceptional == 1
print("Union-closed trace families with full trace", cases)
print("Exactly one impure exception at z=1, all seven nonempty traces")

# Small numbers of locally distinct columns.
U = 1800
H = U-1
assert 1+comb(60, 2) < U
for r in range(61, 358):
    assert 13*r**3 < 3*U*(r-26)**2
assert 27*U-comb(27, 2) > 13*U
assert (23*H-30)//22 + 3 == 1882
assert 72*H - 71 == 129457 < 2**17
print("Fewer than 358 local columns excluded if u >= 1800")

# Normalize x=r/(u-1). Bounds in an interval are simultaneous.
excluded = tested = 0
worst_long = worst_final = 1000
for j in range(1046):
    x, X = F(j, 1000), F(j+1, 1000)
    r0 = max(358, H*x)
    if X < 1 and (1-13/r0)*(1-169/(1-X)/r0) > F(169, U):
        excluded += 1
        continue
    # At least this many full singleton traces per unit u-1
    # when the first (global) average has an exception.
    R = max(0, F(27, 14)*x-F(23, 22)-F(26, H))
    T1 = (F(13, 6)-F(27, H))/(13-x)
    T2 = (F(13, 9)+R-F(27, H))/(13-x)
    T = max(F(1, 9), min(T1, T2))
    assert T <= F(1, 2)
    t0 = T*r0
    assert t0 > 30
    margin = t0*(1-X*(1-T)-F(1, H))-26
    assert margin > 0
    worst_long = min(worst_long, margin)
    # Second average, over a largest row.
    for c in (6, 9):
        R_A = max(0, F(13, 14)*T*x+x-F(23, 22)) if c == 9 else 0
        for p in (0, 1):
            lhs = t0*(1-F(9, H))*(1-p*(X*(1-T)+F(10, H)))
            right = c-p*(x+10*R_A)
            assert right > 0
            margin = lhs - right**2
            assert margin > 0
            worst_final = min(worst_final, margin)
            tested += 1
assert F(1046, 1000) > F(23, 22)
print("Intervals excluded by the triple count", excluded)
print("Remaining intervals", 1046-excluded, "endpoint tests", tested)
print("Long intersection test, minimum margin >=", int(worst_long*1000), "/ 1000")
print("Final test, minimum margin >=", int(worst_final*1000), "/ 1000")


# Check the two structural counts on small closed systems.
def inspect(family, r):
    ranks = {}
    for a in sorted(family):
        below = [b for b in family if b != a and b & a == b]
        ranks[a] = max((1+ranks[b] for b in below), default=0)
        if ranks[a] > 3:
            return False
    generated = 0
    for a in family:
        s = a.bit_count()
        triples = [sum(t) for t in combinations([1 << i for i in range(r)
                                                if (a >> i) & 1], 3)]
        count = sum(not any(b != a and b & a == b and b & t == t
                            for b in family) for t in triples)
        generated += count
        if s >= 3:
            assert count >= comb(s-1, 2)
            l = max(b.bit_count() for b in family if b != a and b & a == b)
            assert 6*count >= s*(s-1)*(s-max(l, 2))
        # Remove a, then group by proper intersections with it.
        if any(a != b and a & b == a for b in family):
            continue
        rest = family-{a}
        traces = {b: b & a for b in rest}
        D = r-s+1
        for x in set(traces.values()):
            if x.bit_count() >= 2:
                assert sum(y == x for y in traces.values()) <= D
                assert all((x & y).bit_count() <= 1
                           for y in traces.values() if x != y)
        q = [sum(y >> i & 1 for y in traces.values())
             for i in range(r) if a >> i & 1]
        assert sum(v*v for v in q) <= len(rest)**2 + D*sum(q)
    assert generated <= comb(r, 3)
    return True


systems = 0
for r in range(1, 5):
    for mask in range(1, 1 << ((1 << r)-1)):
        family = {0} | {a+1 for a in range((1 << r)-1) if mask >> a & 1}
        columns = {frozenset(a for a in family if a >> i & 1) for i in range(r)}
        if len(columns) != r or frozenset() in columns:
            continue
        if all((a & b) in family for a, b in combinations(family, 2)):
            systems += inspect(family, r)
print("Reduced intersection-closed systems with bottom through four points, rank <= 3:", systems)
