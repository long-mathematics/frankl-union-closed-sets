"""Finite checks of the two transfer bounds. Python 3.10+, standard library."""
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions")


def closed(F):
    return all(x | y in F for x, y in combinations(F, 2))


def families(n):
    for m in range(1 << (1 << n)):
        F = {x for x in range(1 << n) if m >> x & 1}
        if closed(F):
            yield F


def margin(u, pattern, weights):
    # For each admissible B the largest allowed R includes all compatible rows.
    for B in families(u):
        R = {x for x in range(1 << u) if all(x | t in B for t in pattern | B)}
        if B <= R:
            assert score(B, weights) >= len(R - B)


def score(B, weights):
    return sum(w * (2 * (x >> i & 1) - 1) for i, w in enumerate(weights) for x in B)


def branches(n):
    V = range(1 << n)
    for S in V:
        petals = [a for a in V if 1 <= a.bit_count() <= 2 and not a & S]
        for k in range(1, n - S.bit_count() + 1):
            for group in combinations(petals, k):
                if not any(x & y for x, y in combinations(group, 2)):
                    yield S, group


def test(F, n, P, w, cases, counts):
    mask = (1 << len(w)) - 1
    labels = range(1 << n)
    B = [set() for i in labels]
    for x in F:
        B[x >> len(w)].add(x & mask)
    assert closed(F)
    A = sum(max(0, score(b, w)) for b in B)
    H = [sum(len(B[J] - B[J ^ S]) for J in labels if J & S == S) for S in labels]
    L = [sum(len(B[J] - B[J | S]) for J in labels if not J & S) for S in labels]
    bad = [{I | S for I in labels for x in B[I] if any(x | t not in B[I | S] for t in P)}
           for S in labels]
    D = list(map(len, bad))
    neg = sum(max(0, -score(b, w)) for b in B)
    assert neg <= (mask + 1)*sum(w)*D[0]
    for pair in (p for p in labels if p.bit_count()==2):
        a, b = (1 << j for j in range(n) if pair >> j & 1)
        for J in labels:
            if J & pair != pair or J in bad[pair]:
                continue
            O, B1, B2, D0 = (B[J ^ v] for v in (pair,a,b,0))
            for mid in (B1,B2):
                up = {x for x in D0 if any(x | y == x for y in mid & D0)}
                assert up - mid <= D0 - O and score(up,w)>=0
            assert sum(len(T-D0) for T in (O,B1,B2)) <= 2*score(D0,w)
            assert sum(score(T,w) for T in (O,B1,B2)) >= (
                (1-2*sum(w))*score(D0,w) - 3*sum(w)*len(D0-O))
            counts['stable squares'] += 1
    for S, group in cases:
        assert all(H[S|p] <= H[S]+H[p] for p in group)
        child = sum(D[S | p] for p in group)
        size = 1 << S.bit_count()
        assert len(group)*D[S] <= sum(((1 << p.bit_count())-1)*H[p] + (1 << p.bit_count())*D[S | p] for p in group)
        assert sum(L[p] for p in group) <= size*(H[S] + A + (mask+1)*child)
        seen = set()
        extras = [set() for i in labels]
        for p in group:
            for I in labels:
                if I & p:
                    continue
                J = I | S | p
                for x in B[I] - B[I | p]:
                    key = (J, x, I & S)
                    assert key not in seen
                    seen.add(key)
                    if x in B[J]:
                        assert x not in B[J ^ S]
                        counts['upper'] += 1
                    elif J not in bad[S | p]:
                        extras[J].add(x)
                        assert all(x | t in B[J] for t in P | B[J])
                        counts['margin'] += 1
                    else:
                        counts['error'] += 1
            for J in bad[S]:
                if J | p not in bad[S | p]:
                    assert B[J | p] - B[J & ~p]
        for J, extra in enumerate(extras):
            if extra:
                assert len(extra) <= score(B[J], w)
        counts['branches'] += 1
    counts['families'] += 1


def main():
    rng = Random(276196)
    for u, P, w in [(1, {1}, [1]), (2, {3}, [2, 2]), (2, {1, 2}, [1, 1])]:
        margin(u, P, w)
        small, large = Counter(), Counter()
        cases = list(branches(4-u))
        for F in families(4):
            test(F, 4-u, P, w, cases, small)
        assert small['families'] == 4960
        print('pattern', sorted(P), 'exhaustive', sorted(small.items()))
        cases = list(branches(5))
        for _ in range(150):
            F = {0} if rng.randrange(2) else set()
            for i in range(rng.randrange(3, 16)):
                x = rng.randrange(1 << (u+5))
                F |= {x} | {y | x for y in F}
            test(F, 5, P, w, cases, large)
        print('pattern', sorted(P), 'sample', sorted(large.items()))
    data = json.loads((Path(__file__).resolve().parents[1] /
                       'four-sets/certificates.json').read_text())
    cases = list(branches(4))
    for index in (10, 12, 13, 14, 15, 16):
        rec = data[str(index)]
        P = set(rec[0])
        num, den = ([75, 75, 50, 50, 50], 48) if index == 13 else (rec[3], rec[2])
        w = [Fraction(x, den) for x in num]
        u = len(w)
        assert 1 <= sum(w) <= Fraction(25, 4) and max(P).bit_length() == u
        samples = Counter()
        for tails in ((3,), (3, 12), (1, 2, 4), (3, 5, 9)):
            for _ in range(3):
                F = {0}
                gens = [t | (p << u) for p in tails for t in sorted(P)]
                for x in gens + [rng.randrange(1 << (u+4)) for _ in range(5)]:
                    F |= {x | y for y in F}
                test(F, 4, P, w, cases, samples)
        print('type C', index, sorted(samples.items()))
    # Two different partial traces and the empty trace can share one endpoint.
    F={0,2,4,6,7}
    assert closed(F)
    # Marked bit 1. The bottom mark is present at every label, the top
    # mark only at the full pair. Hence three failures and one upper endpoint.
    assert len({x & 6 for x in F if x|1 not in F})==3
    assert sum(x&6==6 and x^6 not in F for x in F)==1
    print('PASS')


if __name__ == '__main__':
    main()
