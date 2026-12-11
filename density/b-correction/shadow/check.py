"""Exact checks for the constructions and flux inequality in README.md."""
from fractions import Fraction
from itertools import combinations, permutations
from math import factorial


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def internal_bound(m):
    # Count the ones in each binary position among 0,...,m-1.
    total = 0
    b = 1
    while b < m:
        q, r = divmod(m, 2*b)
        total += q*b + max(0, r-b)
        b *= 2
    return total


def census(n, family):
    """Union of every subfamily below each cube row, then direct edge counts."""
    N = 1 << n
    inside = [0] * N
    up, down, degree = [[0] * n for _ in range(3)]
    rank_sum = two = edges = 0
    for s in range(N):
        contained = 0
        for b in bits(s):
            sub = s ^ b
            contained |= inside[sub]
            i = b.bit_length()-1
            if s in family:
                degree[i] += 1
                if sub in family:
                    edges += 1
                else:
                    down[i] += 1
            elif sub in family:
                up[i] += 1
                rank_sum += s.bit_count()
        if s in family:
            inside[s] = s
        else:
            assert s == 0 or contained != s, (s, "family not union-closed")
            inside[s] = contained
            two += (s ^ contained).bit_count() == 2
    m, e, fall = len(family), sum(up), sum(down)
    assert 2*e <= N
    assert all(u-b == m-2*d for u, b, d in zip(up, down, degree))
    assert n*e-rank_sum-sum(map(internal_bound, up)) <= fall+2*two
    return up, down, degree, rank_sum, two, edges


def check_average():
    for n in range(2, 12):
        N = 1 << n
        M = N//4
        for m in range(M, 2*M+1):
            h = m-M
            # Canonical two-slice construction. Its unused point is the top bit.
            upper = range(M-h, M)
            total = sum(j.bit_count() for j in range(M)) + sum(1+j.bit_count() for j in upper)
            edges = internal_bound(M) + h + internal_bound(h)
            assert edges == internal_bound(m)
            assert 4*total == 2*n*m-2*N + 2*(n*m-2*edges)
            beta = Fraction(m, N)
            if beta >= Fraction(1, 3):
                z = 6*beta-2
                while 0 < z < 1:
                    z *= 4
                assert 2*total >= (n-1)*m
                assert (2*total == (n-1)*m) == (z == 1)
            if n <= 6:
                example = set(range(M)) | {M | j for j in upper}
                u, _, _, _, _, internal = census(n, example)
                assert 2*sum(u) == N and internal == edges
    print("All dyadic average-rank identities and equality tests passed through dimension 11.")


def fractional():
    n = 4
    f = {0, 4, 8, 12, 15}
    sums = [0]*n
    for perm in permutations(range(n)):
        relabelled = {sum(1 << perm[i] for i in range(n) if s & (1 << i)) for s in f}
        u, b, d, L, T, _ = census(n, relabelled)
        assert sum(u) == 8 and b == [1]*n and L == 16 and T == 3
        for i in range(n):
            sums[i] += u[i]
            assert 2*d[i] == 5+b[i]-u[i]
    means = [Fraction(z, factorial(n)) for z in sums]
    assert means == [2]*4
    assert n*8-16-sum(internal_bound(int(z)) for z in means) == 12 > 4+2*3
    print("All 24 relabellings at density 5/16 give symmetrized u=(2,2,2,2), b=(1,1,1,1); flux requires 12 <= 10.")


def stress(d, k, ell, beta):
    M = 1 << d
    t = d-k
    T = (1 << ell)-(k-1)-ell
    C, E = (1 << k)-1, ((1 << ell)-1) << k
    D = (M-1) ^ (C | E)
    assert D and 2*t <= T <= 1 << t
    # A down-set on the noncontrol bits, extended in simplicial order.
    seed = {0} | {1 << i for i in range(t)} | {1 | (1 << i) for i in range(1, t)}
    candidates = sorted(set(range(1 << t))-seed, key=lambda x: (x.bit_count(), x))
    downset = seed | set(candidates[:T-len(seed)])
    holes = {y for y in range(M) if
             (not y & C and y & D)
             or (y.bit_count() == 1 and y & ((C ^ 1) | E))
             or (y & C == 1 and y >> k in downset)}
    assert len(holes) == M >> k
    g = set(range(M)) - holes
    blocks = (1 << k)*(4*beta-1) + 1
    assert blocks.denominator == 1 and 1 <= blocks < (1 << k)
    start = (1 << k) - int(blocks)
    h = {y for y in range(M) if (y & C) >= start}
    h.remove(start)
    family = {y << 2 for y in g} | {(y << 2) | 3 for y in h} | {((M-1) << 2) | 1}
    n, m = d+2, len(family)
    assert Fraction(m, 4*M) == beta and (4*M-1) in family
    for i, j in combinations(range(n), 2):
        assert any(((s >> i) ^ (s >> j)) & 1 for s in family)
    u, b, deg, _, _, _ = census(n, family)
    assert min(u) > 0 and sum(u) >= 2*len(g)-1
    rare = [i for i in range(n) if 2*deg[i] < m]
    assert {i+2 for i in range(d) if D & (1 << i)} <= set(rare)
    print(f"n={n} m={m} beta={beta}, separating, nonempty classes={n}, strict signs={len(rare)}, shadow={sum(u)}/{4*M}")


if __name__ == "__main__":
    check_average()
    fractional()
    # A large explicit instance: verify the hypotheses and certified lower bounds
    # using the construction formula, without enumerating 2**1000 vertices.
    n, k, ell, beta = 1000, 20, 12, Fraction(5, 16)
    d, M = n-2, 1 << (n-2)
    assert 2*(d-k) <= (1 << ell)-(k-1)-ell <= (1 << (d-k))
    blocks = (1 << k)*(4*beta-1)+1
    assert blocks.denominator == 1 and 1 <= blocks < (1 << k)-1
    assert Fraction(2*(M-(M >> k))-1, 4*M) > Fraction(4999995, 10**7)
    assert n-k-ell == 968
    print("Construction arithmetic at n=1000, density 5/16: at least 968 strict signs and shadow density > 0.4999995.")
    for params in [(12, 3, 5), (16, 4, 6)]:
        for density in [Fraction(1, 4), Fraction(5, 16)]:
            stress(*params, density)
