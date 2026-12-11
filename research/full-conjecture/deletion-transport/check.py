"""Exact finite diagnostics for the deletion/transport research note."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb, factorial


def closure(gens):
    F = {0}
    for g in gens:
        F |= {a | g for a in F}
    return F


# Five generator variables, four pairs of complementary incidence rows.
rows = [s for j in range(1, 5) for s in (1 | (1 << j), 31 ^ (1 | (1 << j)))]
x = [Q(2, 3)] + [Q(1, 3)] * 4
assert sum(x) == 2
assert all(sum(x[j] for j in range(5) if r >> j & 1) == 1 for r in rows)
assert all(any(2 * (s & r).bit_count() < s.bit_count() for r in rows)
           for s in range(1, 32))
gens = [sum(1 << i for i, r in enumerate(rows) if r >> j & 1) for j in range(5)]
F = closure(gens)
assert len(F) == 21
assert [sum(a >> i & 1 for a in F) for i in range(8)] == [13, 17] * 4
print('Rounding obstruction: 21 members, degrees 13,17 repeated four times.')

# Approximate closure: exact numerator and denominator, evaluated as a fraction.
n, k, b = 10000, 4000, 6200
L = comb(n, k)
m = 1 + L + sum(comb(n, j) for j in range(b, n + 1))
missing = L * sum(comb(k, j) * comb(n-k, k-j) for j in range(2*k-b+1, k))
assert Q(367, 10**19) < Q(missing, m*m) < Q(368, 10**19)
print('Layer-tail missing-union probability lies in (3.67e-17, 3.68e-17).')

# Exact marginals of the proposed layer coupling, at n=10, k=4, r=5.
layer = [a for a in range(1 << 10) if a.bit_count() == 4]
target = [a for a in range(1 << 10) if a.bit_count() == 5]
left, right, output = Counter(), Counter(), Counter()
for B in target:
    inside = [a for a in layer if a & B == a]
    for A in inside:
        for C in inside:
            if A | C == B:
                left[A] += 1
                right[C] += 1
                output[B] += 1
assert len(left) == len(right) == len(layer) == 210
assert len(output) == len(target) == 252
assert len(set(left.values())) == len(set(right.values())) == len(set(output.values())) == 1
assert sum(left.values()) == sum(right.values()) == sum(output.values())
print('Layer coupling: exact uniform 210 parent atoms and 252 output atoms.')

# Quotient witness and graph covariance example.
for k in range(1, 8):
    F = set(range(1 << k)) | {(1 << (k+1))-1}
    assert all(a | b in F for a, b in combinations(F, 2))
    assert {a >> k for a in F} == {0, 1}
    assert Q(sum(a >> k for a in F), len(F)) == Q(1, 2**k+1)
F = set(range(8)) - {4}
assert all(a | b in F for a, b in combinations(F, 2))
assert Q(sum(a & 3 == 3 for a in F), 7) - Q(4, 7)**2 == Q(-2, 49)
print('Quotient fiber and covariance examples passed.')

# Exhaustive small-family check of hitting probabilities by three methods.
# All families here include empty and full sets; coordinates are labelled.
family_count = member_count = 0
for n in range(1, 5):
    U = (1 << n)-1
    for mask in range(1 << (U-1)):
        F = [0] + [a for a in range(1, U) if mask >> (a-1) & 1] + [U]
        S = set(F)
        if any(a | b not in S for a, b in combinations(F, 2)):
            continue
        family_count += 1
        member_count += len(F)-2
        m = len(F)
        a = {B: sum(C & B == C for C in F) for B in F}
        # Exact counts of selected subsets by union and number of members.
        dp = Counter({(0, 0): 1})
        for C in F:
            nxt = dp.copy()
            for (B, j), v in dp.items():
                nxt[B | C, j+1] += v
            dp = nxt
        # Recursion on strict upward jumps of the iid walk.
        h = {0: Q(1)}
        for B in F[1:]:
            h[B] = sum(h[A] * Q(sum((A | C) == B for C in F), m-a[A])
                       for A in F if A != B and A & B == A)
            if B == U:
                assert h[B] == 1
                continue
            d = m-a[B]
            integral = sum(Q(d*dp[B, j]*factorial(j)*factorial(m-j-1), factorial(m))
                           for j in range(a[B]+1))
            mu = {B: 1}
            for C in reversed(F):
                if C != B and C & B == C:
                    mu[C] = -sum(v for E, v in mu.items() if C & E == C)
            mobius = sum(Q(d*v, m-a[C]) for C, v in mu.items())
            assert h[B] == integral == mobius
        coatoms = [B for B in F[:-1] if not any(B != C and B & C == B for C in F[:-1])]
        assert sum(h[B] for B in coatoms) <= 1
        if n == 3 and len(F) == 8:
            assert sum(h[B] for B in coatoms) == Q(5, 7)
assert (family_count, member_count) == (2321, 14230)
print('2321 families, 14230 proper nonempty members: exact hitting identities passed.')
