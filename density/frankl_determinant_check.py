#!/usr/bin/env python3
"""Exact tests for a proposed lower bound on the Gram determinant.

Usage: python3 frankl_determinant_check.py
Add --cyclic for the extra census of cyclic families on 6, 7 and 8 points.
All mathematical comparisons are integer comparisons.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import lcm
import argparse
import json


def families(n, cyclic=False):
    """Generate union-closed families with bottom and top.

    A family is encoded by a bit mask with bit A indicating the set A.
    Start at {empty, full}. Adjoining one set to a union-closed family
    just adjoins its unions with all current members. In cyclic mode
    adjoin its entire orbit instead. In ordinary mode, mark every relabeling
    seen, but expand only one representative. Python integers are unbounded.
    """
    top = (1 << n) - 1
    initial = 1 | (1 << top)
    frontier, seen = [initial], {initial}
    if cyclic:
        orbits = {tuple(sorted({((x << j) | (x >> (n-j))) & top
                                for j in range(n)})) for x in range(1, top)}
        candidates = sorted(orbits)
    else:
        relabels = [tuple(1 << sum(1 << p[j] for j in range(n) if (x >> j) & 1)
                          for x in range(top+1)) for p in permutations(range(n))]
        candidates = [(x,) for x in range(1, top)]
    while frontier:
        mask = frontier.pop()
        F = tuple(x for x in range(top+1) if (mask >> x) & 1)
        yield F
        for orbit in candidates:
            if (mask >> orbit[0]) & 1:
                continue
            new = set(F)
            for x in orbit:
                new.update({x | y for y in new})
            new_mask = sum(1 << y for y in new)
            if new_mask in seen:
                continue
            if cyclic:
                seen.add(new_mask)
            else:
                seen.update(sum(p[y] for y in new) for p in relabels)
            frontier.append(new_mask)


def data(F):
    """Return N, maximum degree, product of L1 masses and Gram determinant."""
    N, top = len(F), max(F)
    Fset = set(F)
    assert len(Fset) == N and 0 in Fset
    d = max(sum((x >> j) & 1 for x in F) for j in range(top.bit_length()))
    R, numer, denom = 1, 1, 1
    for a in F:
        mult = Counter(a | b for b in F)
        assert mult.keys() <= Fset
        mu = {}
        for u in sorted(mult):
            mu[u] = 1 if u == a else -sum(t for v, t in mu.items() if (v | u) == u)
        R *= sum(abs(r) for r in mu.values())
        l = lcm(*mult.values())
        numer *= sum(r*r*(l//mult[u]) for u,r in mu.items())
        denom *= l
    return N, d, R, Fraction(numer, denom)


def census(n, cyclic):
    stats = Counter(total=0, unweighted_fail=0, weighted_fail=0,
                    weighted_equal=0, hadamard_equal=0)
    for F in families(n, cyclic):
        N, d, R, gram = data(F)
        assert 0 < gram <= 1
        assert R**2 <= gram * N**N
        stats['total'] += 1
        stats['hadamard_equal'] += (gram == 1)
        stats['unweighted_fail'] += (R < N**(N-d))
        score = gram * Fraction(N)**(2*d-N)
        stats['weighted_fail'] += (score < 1)
        stats['weighted_equal'] += (score == 1)
        if score < 1 and 'first_failure' not in stats:
            stats['first_failure'] = list(F)
    return dict(stats)


def cyclic_orbit_census(n):
    """Work directly on rotation orbits. All sets in one orbit contribute
    equal factors by symmetry. Precompute the required pairs of orbits."""
    full=(1 << n)-1
    orbits = sorted({tuple(sorted({((x << j) | (x >> (n-j))) & full
                                    for j in range(n)})) for x in range(full+1)})
    b = {x: 1 << i for i,o in enumerate(orbits) for x in o}
    table = [[sum({b[o[0] | y] for y in p}) for p in orbits] for o in orbits]
    # Repeated closure on orbits. Pairing the first member of o with all of
    # p suffices, as any pair can be rotated to such a pair.
    def add(f,j):
        pending = 1 << j
        while pending:
            bit = pending & -pending
            pending ^= bit
            f |= bit
            row = table[bit.bit_length()-1]
            todo = f
            while todo:
                v = todo & -todo
                todo ^= v
                pending |= row[v.bit_length()-1] & ~f
        return f
    init = b[0] | b[full]
    stack, seen = [init], {init}
    stats = Counter(total=0, unweighted_fail=0, weighted_fail=0,
                    weighted_equal=0, hadamard_equal=0)
    while stack:
        f = stack.pop()
        stats['total'] += 1
        for j in range(1,len(orbits)-1):
            if not (f >> j) & 1:
                new = add(f,j)
                if new not in seen:
                    seen.add(new)
                    stack.append(new)
        active = [o for j,o in enumerate(orbits) if (f>>j)&1]
        F = [x for o in active for x in o]
        N, d = len(F), sum(x & 1 for x in F)
        R, numer, denom = 1, 1, 1
        for o in active:
            a = o[0]
            mult = Counter(a | y for y in F)
            mu = {}
            for u in sorted(mult):
                mu[u] = 1 if u == a else -sum(t for v,t in mu.items() if (v|u)==u)
            R *= sum(abs(t) for t in mu.values())**len(o)
            l = lcm(*mult.values())
            numer *= sum(t*t*(l//mult[u]) for u,t in mu.items())**len(o)
            denom *= l**len(o)
        assert 0 < numer <= denom
        assert R**2 * denom <= numer*N**N
        stats['hadamard_equal'] += (numer == denom)
        stats['unweighted_fail'] += (R < N**(N-d))
        score = Fraction(numer,denom)*Fraction(N)**(2*d-N)
        stats['weighted_equal'] += (score == 1)
        stats['weighted_fail'] += (score < 1)
        if score < 1 and 'first_failure' not in stats:
            stats['first_failure'] = sorted(F)
    return dict(stats)


def small_upset_estimates():
    """Check the two numerical sufficient estimates for dimensions 5-7."""
    for n in range(5,8):
        s = 1 << n
        for N in range(2,s+1):
            for ell in range(max(1,N-s//2),N):
                assert (4**(N-1) >= N**(2*ell)
                        or s**(2*ell-1) >= 2**min(n,s-N)*N**(2*ell-1))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cyclic', action='store_true')
    opts = parser.parse_args()
    small_upset_estimates()
    print('Up-set estimates for dimensions 5 through 7 passed')
    five = {0}
    for i in range(5):
        edge = (1 << i) | (1 << ((i+1) % 5))
        five.update({x | edge for x in five})
    N,d,R,gram = data(sorted(five))
    assert (N,d,R) == (17,10,12*4**10*2**5)
    assert R < N**(N-d) and gram*N**3 > 1
    print('Five-cycle',json.dumps(dict(N=N,d=d,R=R,threshold=N**(N-d),
                                      gram=str(gram),score=str(gram*N**3))))
    for n in range(1,6):
        stat = census(n,False)
        assert stat['total'] == (1,3,14,165,14480)[n-1]
        print('Unlabeled',n,json.dumps(stat,sort_keys=True),flush=True)
    if opts.cyclic:
        for n in (6,7):
            result = census(n,True)
            assert result == cyclic_orbit_census(n)
            print('Cyclic',n,json.dumps(result,sort_keys=True),flush=True)
        print('Cyclic',8,json.dumps(cyclic_orbit_census(8),sort_keys=True),flush=True)


if __name__ == '__main__':
    main()
