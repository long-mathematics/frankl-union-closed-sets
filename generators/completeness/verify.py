"""Exact checks for the finite examples in Frankl-completeness of linear set systems.

Run python3 verify.py with Python 3.10 or later. The optional --all-pairs
also tests all 54,331,641 ordered unions in the extension of the K5 example.
These checks supplement the arguments in the note.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import isqrt
import sys

if not __debug__:
    raise RuntimeError("Run without optimization so assertions are active.")


def triple_certificate(edges, assignments):
    """Check all incidence and ordered-pair budgets in Section 6."""
    edges = edges.split()
    assignments = [tuple(map(int, t.split(','))) for t in assignments.split()]
    assert len(edges) == len(assignments)
    w = Counter()
    for edge, amounts in zip(edges, assignments):
        assert len(set(edge)) == len(edge) == len(amounts) == 3
        for v, value in zip(edge, amounts):
            assert value >= 0
            w[v] += value
    assert sum(w.values()) > 0
    mult = Counter(pair for e in edges for pair in permutations(e, 2))
    used = Counter()
    for e, amounts in zip(edges, assignments):
        for v, value in zip(e, amounts):
            outgoing = []
            for j in e:
                if v == j:
                    continue
                amount = value if mult[v,j] == 2 else w[j]
                outgoing.append(amount)
                used[v,j] += amount
            assert min(outgoing) >= value and sum(outgoing) >= 3*value
    assert all(used[v,j] <= w[j] for v,j in mult)


def linear(edges, weights):
    """Compute (1) exactly at every point of the specified linear system."""
    g = edges.split()
    assert all(len(set(a) & set(b)) <= 1 for a,b in permutations(g, 2))
    w = dict(zip(sorted(set(''.join(g))), weights, strict=True))
    for v in w:
        total = Fraction(0)
        for e in g:
            if v in e:
                x = sorted(w[j] for j in e if j != v)
                total += min(Fraction(sum(x[:t]), 2**t-1) for t in range(1,len(x)+1))
        assert total >= w[v], (v,total,w[v])


def negative_test(edges, multipliers, expected):
    """Use full petals at each center. Their combined balances are negative."""
    g = [sum(1 << (int(v)-1) for v in e) for e in edges.split()]
    n = max(g).bit_length()
    totals = [0] * n
    for i, factor in enumerate(multipliers):
        assert factor >= 0
        incident = [a for a in g if a & (1 << i)]
        rows = [s for s in range(2**n) if not s & (1 << i)
                or any(s & a == a for a in incident)]
        assert all(a in rows for a in g)
        for j in range(n):
            totals[j] += factor * (2*sum(s >> j & 1 for s in rows) - len(rows))
    assert len(multipliers) == n and totals == [expected]*n and expected < 0
    print(edges, 'combined signed counts', totals)


def closure(g):
    rows = {0}
    for a in g:
        rows |= {x | a for x in rows}
    return rows


def k5():
    from itertools import combinations
    edges = list(combinations(range(5),2))
    stars = {sum(1 << i for i,e in enumerate(edges) if v in e) for v in range(5)}
    base = closure(stars)
    assert len(base) == 27 and all(sum(x >> j & 1 for x in base) == 19 for j in range(10))
    tags = 1023 << 10
    family = base | {tags | x for x in range(1024)}
    for i in range(10):
        b = closure(stars | {1 << j for j in range(10) if j != i})
        assert len(b) == 632
        family |= {(tags ^ (1 << (10+i))) | x for x in b}
    counts = [sum(x >> i & 1 for x in family) for i in range(20)]
    assert len(family) == 7371 and counts == [3663]*10 + [6712]*10
    print("K5 counts: 19/27, 3663/7371, 6712/7371")
    if '--all-pairs' in sys.argv:
        for x in family:
            assert all((x | y) in family for y in family)
        print("Ordered pairs checked:", len(family)**2)


def small_cases():
    # Round square roots down to prove the three final inequalities of Section 3.
    def root(q):
        scale = 10**6
        return Fraction(isqrt(q.numerator * scale**2 // q.denominator), scale)
    for k,t in [(2,2),(3,2),(3,3)]:
        a,b = 2**k-1,2**t-1
        assert (2*root(Fraction(1,b)) + 2*(t-1)*root(Fraction(k,a*b))
                >= Fraction(k*(k+1),a))
    print('Three small radical inequalities passed.')


if __name__ == '__main__':
    small_cases()
    k5()
    linear('123 145 267 389', [2,2,2,1,1,1,1,1,1])
    linear('123 345 567 789 9ab', [2,2,4,3,5,3,5,3,4,2,2])
    triple_certificate('123 124 345', '1,1,1 1,1,1 1,1,1')
    triple_certificate('123 124 356 478', '3,3,4 3,3,4 2,3,3 2,3,3')
    triple_certificate('123 124 356 567', '2,2,2 1,1,2 2,2,2 1,1,2')
    triple_certificate('123 124 356 678 890', '8,8,8 4,4,8 8,10,8 6,8,7 3,5,5')
    triple_certificate('123 124 356 678 789', '2,2,2 1,1,2 2,2,2 2,2,2 1,1,2')
    print('Two linear examples and all five overlap certificates passed.')
    negative_test('123 345 567 789', [36,36,92,51,108,51,92,36,36], -192)
    negative_test('123 124 356 678', [240,240,208,81,96,172,66,66], -96)
