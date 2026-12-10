"""Exact integer proof for two overlapping triples. No external data.
Python 3.10+. See frankl_restrictions.md for the mathematical reduction.

run: python3 -IB overlap.py
"""
from dataclasses import dataclass
from functools import cache
from math import comb

if not __debug__:
    raise SystemExit("Assertions are required. Run without -O or -OO.")


@dataclass(frozen=True)
class Case:
    k: int
    tmask: int
    a: int
    b: int
    z: int
    base: int
    impure: int
    ell: int
    s: int
    L: int
    G: int
    count: int
    odd: int
    even: int

    @property
    def size(self):
        return 6 - self.k

    @property
    def weights(self):
        return self.a*self.k + self.b*(self.size-self.k)


CASES = (Case(1, 25, 41, 25, 69, 47, 69, 6, 5, 72, 1224, 808154, 231, 244),
         Case(2, 11, 31, 24, 54, 66, 50, 7, 3, 28, 289, 2216, 269, 284))


def local(c):
    # Larger bit masks have already been decided. Each leaf is visited once.
    S, T = 7, c.tmask
    U = S | T
    assert U+1 == 1 << c.size
    score = [c.a*(h & S & T).bit_count() + c.b*(h & (S ^ T)).bit_count()
             - c.z for h in range(U+1)]
    # A cube on A has all 8 traces with the same subset of U minus A.
    def cubes(A):
        return [frozenset(h for h in range(U+1) if h & (U ^ A) == j)
                for j in range(U+1) if j & A == 0]

    cubes_s, cubes_t = cubes(S), cubes(T)
    assert all(len(X) == 8 for X in cubes_s + cubes_t)
    least = {}
    count = 0

    def visit(i, H, d):
        nonlocal count
        if i >= 0:
            visit(i-1, H, d)
            if ((i | S) == i or (i | S) in H) and ((i | T) == i or (i | T) in H):
                if all((i | j) == i or (i | j) in H for j in H):
                    visit(i-1, H | {i}, d+score[i])
            return
        count += 1
        w = len(H)
        g = c.s*d + c.L*(w-c.ell)
        assert d >= 0 and g >= 0
        if 0 not in H:
            assert d >= c.impure
        if S in H and T in H and all(not j or j.bit_count() >= 3 for j in H):
            assert 3 <= w <= (17 if c.k == 1 else 6)
            assert d >= c.base + 25*max(0, w-4)
        if w >= 8:
            hit = (int(any(X <= H for X in cubes_s))
                   + int(any(X <= H for X in cubes_t)))
            if hit:
                key = hit, 0 in H
                least[key] = min(least.get(key, g), g)

    visit(U-1, {U}, score[U])
    assert count == c.count
    assert min(least[2, True], least[2, False]) >= c.G
    assert min(least[1, True], least[1, False]) + least[1, False] >= c.G
    print('overlap', c.k, 'fibres', count, 'min g by (cubes, pure)', sorted(least.items()))


@cache
def singles(h, spare, v, rem):
    # Assign at most 'spare' nonmaximal columns to h maximal columns.
    if not h:
        return 0
    return max(min(rem, (1 << a)*v) + singles(h-1, spare-a, v, rem)
               for a in range(spare+1))


@cache
def capacity(C, ell, b, refine):
    """Upper bound on total adjusted nonempty weight in the avoiding family.
    Either the top has maximum weight, or there are at most two maximal columns.
    """
    if C < ell:
        return 0
    # One maximal column, or at most two with arbitrary top weight.
    # With two, either u=2 and there are <=3 rows, or u>=3.
    best = max(C, min(3*b, 2*C-ell), 2*C-2*ell)
    for v in range(ell, min(C, b)+1):
        # Now the top has weight v and every weight is <= v.
        for u in range(3, 2+(C-v)//ell):
            rem = C-v-(u-1)*ell
            assert rem >= 0
            for j in range(3, u+1):
                B = (1 << (u-j))*v
                for h in range(j+1):
                    p = sum((i-2)*comb(h, i) for i in range(2, min(h, j-2)+1))
                    used = sum(comb(h-1, i-1) for i in range(2, min(h, j-2)+1))
                    if rem < ell*used:
                        continue
                    A = singles(h, u-j, v, rem-ell*used)
                    D = j*rem+A
                    R = (D-p*ell)//2
                    if refine and u == j and j >= 4 and h >= 2:
                        matches = min(h-1, j-3)
                        if j == h == 4:
                            matches = 3
                        R = min(R, (D-p*ell-matches*max(0,min(v,rem-ell*used)-ell))//2)
                    if refine and j >= 5:
                        # A maximal matching in the graph of pair traces.
                        R = min(R, ((ell+2*B)*D + ell*(A+B*(j//2)))//(3*ell+4*B))
                        if h:
                            # Unions of pairs with one fixed singleton.
                            R = min(R, ((ell+B)*D + ell*(A+rem))//(3*ell+2*B))
                    best = max(best, min(((1 << u)-1)*v, u*ell+v+R))
    return best


def check(c, refine):
    print("Refinements enabled", refine)
    r = 15-c.size  # Larger r decreases C and leaves all other tests unchanged.
    b = 1 << c.size
    if refine:
        odd, even = c.odd, c.even
    else:
        odd, even = (225, 240) if c.k == 1 else (265, 280)
    for parity, cutoff in ((1, odd), (0, even)):
        smallest_slack = None
        for m in range(2-parity, cutoff, 2):
            t = (m-1)//2
            cap = c.weights*t - c.z*m
            for w in range(3, (17 if c.k == 1 else 6)+1):
                budget = cap - c.base - 25*max(0, w-4)
                if budget < 0:
                    continue
                assert budget < 4*c.impure and r >= 4
                need = m-t-w
                assert need > 0
                C = t-(r-1)*c.ell+(c.s*budget-c.G)//c.L
                bound = capacity(C, c.ell, b, refine)
                slack = need-bound
                assert slack > 0, (c, m, w, C, bound, need)
                smallest_slack = min(smallest_slack or slack, slack)
        print('q >= 15, overlap', c.k, 'parity', parity,
              'excluded through', cutoff-2, 'minimum slack', smallest_slack)


if __name__ == '__main__':
    for case in CASES:
        local(case)
        check(case, False)
        check(case, True)
    print('PASS')
