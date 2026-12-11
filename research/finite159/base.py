"""Replay nonnegative combinations of rank, Gram and Shannon inequalities."""
from collections import defaultdict
from functools import cache
from math import comb, perm
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
ROOT = Path(__file__).resolve().parent
LOG = 10**16
DEN = 10**50
WT = 10**12
PRICE = 10**16


def series(u, v):
    # 2 atanh(u/v) for 0 <= u/v <= 1/3. Floor each term.
    assert 0 <= 3*u <= v and v > 0
    a, b, total = u, v, 0
    for i in range(24):
        total += (2*LOG*a) // ((2*i+1)*b)
        a *= u*u
        b *= v*v
    # Tail <= (9/4) * 3^(-49) < 1/LOG.
    return total, total+25


@cache
def logs(p, q=1):
    assert type(p) is type(q) is int and min(p,q)>0
    if p<q:
        lo, hi = logs(q,p)
        return -hi, -lo
    z = 0
    while p >= 2*q:
        z += 1
        q *= 2
    lo, hi = series(p-q,p+q)
    a, b = series(1,3)
    return lo+z*a, hi+z*b


def k(a,b,u):
    return min(a,b), max(a,b), u


def F(a):
    return k(a,a,a)


def S(a):
    return ('S',a)


def W(a,b,u):
    return ('w',a,b,u)


@cache
def hull(a):
    return [tuple(map(int,r.split())) for r in (ROOT / f'h{a}').read_text().splitlines()]


class Rows(dict):
    def add(self,terms,*label,bb=0):
        assert label not in self
        self[label] = terms,bb

    def eq(self,terms,*label,bb=0):
        self.add(terms,*label,bb=bb)
        self.add([(v,-w) for v,w in terms],*label,'rev',bb=-bb)


@cache
def gram(n, a, b, u, l):
    j = a + b - u
    return sum(((-1) ** i * comb(l, i) * perm(j, l - i) * perm(n - u, l - i) * perm(a - j, i) * perm(b - j, i) for i in range(l + 1)))

def model(o, n, L, t, e0, d=3, disj=True, extra=True, limited=False):
    o.n = n
    o.L = L
    o.d = d
    A = range(d, n - 1)
    rn = lambda a, b: range(max(a, b), min(n, a + b) + 1)

    def rankSum(j, c):
        return [(S(j), c)] + ([(F(j), c)] if j < n - 1 else [])
    eq = o.eq
    add = o.add
    eq([(F(a), 1) for a in A], 'size', bb=L)
    eq([(S(n), 1)], 'u', bb=1)
    eq([(S(b), 1) for b in range(d, n)], 'sum', bb=n)
    add([(S(b), n - 1 - b) for b in A], 'comps', bb=n - 1)
    add([(k(a, a + 1, a + 1), -1) for a in range(d, n - 2)], 'edges', bb=-e0 * n)
    add([(F(a), a) for a in A] + [(S(b), (e0+2) * (n - 1 - b)) for b in A], 'tot', bb=n * t)
    for a in A:
        f = F(a)
        e = n - a

        def sm(w):
            return [(k(a, b, u), w(b, u)) for b in A for u in rn(a, b)]

        def inner(w):
            return [(W(a, b, u), w(u - b - 1, n - u)) for b in range(d, n) for u in rn(a, b) if b < u]

        def outer(w):
            return [(W(a, b, b), w(n - 1 - b)) for b in range(a, n)]
        eq(sm(lambda b, u: 1) + [(f, -L)], 'mass', a)
        eq(inner(lambda i, j: 1) + [(f, -a)], 'im', a)
        eq(outer(lambda i: 1) + [(f, -e)], 'om', a)
        eq([(W(a, n, n), 1), (f, -1)], 'top', a)
        eq([(W(a, a, a), 1)], 'nest', a)
        add(sm(lambda b, u: a + b - u) + [(f, -t * a)] + inner(lambda i, j: (e0+2) * i), 'di', a)
        add(sm(lambda b, u: u - a) + [(f, -t * e)] + inner(lambda i, j: (e0+2) * j) + outer(lambda i: (e0+2) * i), 'do', a)
        add(inner(lambda i, j: i + j) + outer(lambda i: i) + [(f, 1 - n)], 'cover', a)
        if disj and d == 3:
            for ext in (0, 1):
                add([(t, u - a if ext else a + 3 - u) for u in rn(a, 3) for t in [k(a, 3, u), W(a, 3, u)]] + [(f, -(e if ext else a))], 'trdis', a, ext)
            add([(k(a, 3, u), 1) for u in rn(a, 3)] + [(f, -(n // 3))], 'cap', a)
            if a == 3:
                add([(k(3, 3, u), 1) for u in (4, 5)], 'disj')
            add([(k(a, 3, a), 1), (W(a, 3, a), 1), (f, -(a // 3))], 'within', a)
            if e >= 3:
                add([(k(a, 3, a + 3), 1), (W(a, 3, a + 3), 1), (f, -(e // 3))], 'beyond', a)
        for b in A:
            for u in rn(a, b):
                j = a + b - u
                add([(k(a, b, u), 1)] + rankSum(u, -comb(u, a) * comb(a, j)), 'hi', a, b, u)
        for r in range(e + 1):
            u = a + r

            def term(j, c):
                b = r + j
                return [] if b < d else [(W(a, b, u), c)] + ([(k(a, b, u), c)] if b < n - 1 else [])
            add(term(a, 1) + [(f, -comb(e, r))], 'sz', a, r)
            for j in range(max(0, d - r), a):
                add(term(j, 1) + term(a, -comb(a, j)), 'share', a, r, j)
            if a <= 6:
                for i, row in enumerate(hull(a)):
                    add(sum([term(j, int(v)) for j, v in enumerate(row, 1) if v], []), 'hull', a, r, i)
            else:
                for j in range(max(1, d - r + 1), a):
                    add(term(j - 1, a - j + 1) + term(j, 1 - j) + term(a, -comb(a, j)), 'shadow', a, r, j)
                if extra:
                    for j in range(max(1, d - r), a):
                        for z in (1, 2, 4, 8, 16):
                            if z >= comb(a, j) or (limited and j > 3):
                                continue
                            add(term(j, 2 * z) + term(a, -z * (z + 1)) + sum([term(p, -comb(p, j) * comb(j, 2 * j - p)) for p in range(j + 1, min(2 * j, a) + 1)], []), 'jpair', a, r, j, z)
    if d == 3:
        add([(W(3, b, u), 1) for b in range(3, n) for u in rn(3, b) if u - b > 1], 'order3')
        for r in range(3, n - 2):
            for j in range(4):
                b = r + j
                u = r + 3
                add([(('cube', r), comb(3, j)), (W(3, b, u), -1)] + ([(k(3, b, u), -1)] if b < n - 1 else []), 'cube', r, j)
        eq([(('cube', r), 1) for r in range(3, n - 2)] + [(F(3), -1)], 'cubes')
    for b in range(d, n):
        eq([(W(a, b, u), 1) for a in A for u in rn(a, b)] + [(S(b), -L)], 'removed', b)
        add([(W(a, b, b), -1) for a in A if a <= b] + [(S(b), L - t)], 'avoid', b)
    return A
