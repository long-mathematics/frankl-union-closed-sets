"""Bitset test for the local obstruction of the six-level manuscript.

Rows are nonempty integer masks on contiguous, separated columns. The return
value is a necessary witness only. This file is separate from the bound proof.
"""
from itertools import combinations
import json
import sys


def bits(mask):
    while mask:
        x = mask & -mask
        yield x
        mask ^= x


def prepare(family):
    rows = sorted(set(family)-{0}, key=lambda x: (x.bit_count(), x))
    assert rows and all(type(x) is int and x > 0 for x in rows)
    U = rows[-1]
    assert U == (1 << U.bit_length()) - 1
    set_rows = set(rows)
    assert all(a | b in set_rows
               for a in rows for b in rows), "Family must be union closed"
    columns = {x: sum(1 << i for i, r in enumerate(rows) if r & x) for x in bits(U)}
    assert len(set(columns.values())) == len(columns), "Identify equal columns first"
    return rows, columns


def obstruction(family):
    """Return (A, B, x, y) using masks, or None if the test excludes the family."""
    rows, col = prepare(family)
    allrows = (1 << len(rows))-1

    def above(a):
        choices = allrows
        for x in bits(a):
            choices &= col[x]
        return choices

    def highest(mask):
        # Queries have a greatest row by union closure.
        return rows[mask.bit_length()-1] if mask else 0

    up = {a: above(a) for a in rows}
    down = {a: allrows ^ sum(1 << i for i,b in enumerate(rows) if b & ~a) for a in rows}
    rank = {}
    for a in reversed(rows):
        rank[a] = max((1+rank[b] for b in rank if b & a == a), default=0)
    possible = [a for a in rows if rank[a] >= 6]
    if not possible:
        return None
    singleton = {highest(allrows & ~c) for c in col.values()}
    # For D equal to W with one point forbidden and then maximized,
    # record any jump of at least two in complementary rank.
    jumps = set()
    for w in rows:
        for i in bits(w):
            d = highest(down[w] & ~col[i])
            if d and rank[d] >= rank[w]+2:
                jumps.add(d)
    # A < V < D allows Y = D in the complementary obstruction.
    possible = [a for a in possible if any(
        (up[a] & down[d]).bit_count() >= 3 for d in jumps)]
    if not possible:
        return None
    for x,y in combinations(col, 2):
        b = highest(allrows & ~(col[x] | col[y]))
        if not b or b in singleton:
            continue
        for a in possible:
            if a & ~b or rank[a]-rank[b] < 3:
                continue
            interval = up[a] & down[b]
            if interval.bit_count() < 8:
                continue
            # No pair of points may meet all proper differences.
            proper = interval & ~(up[a] & down[a])
            if any(not (proper & ~(col[i] | col[j]))
                   for i,j in combinations(bits(b ^ a), 2)):
                continue
            # A lift is a row above A containing both endpoints,
            # with no member strictly above A inside its intersection with B.
            lifts = up[a] & col[x] & col[y]
            for flag in bits(proper):
                lifts &= ~up[rows[flag.bit_length()-1]]
                if not lifts:
                    break
            if not lifts:
                return a,b,x,y
    return None


def literal(family):
    """Reference test directly in the complementary intersection system."""
    rows, columns = prepare(family)
    U = rows[-1]
    closed = [U ^ a for a in reversed(rows)]
    rank = {}
    for a in closed:
        rank[a] = max((rank[b]+1 for b in rank if b & a == b), default=0)

    def cl(s):
        c = U
        for w in closed:
            if s & w == s:
                c &= w
        return c  # U also denotes an undefined join.

    singles = {cl(x) for x in columns}
    for X in closed:
        if rank[X] < 6:
            continue
        bad = False
        for w in closed:
            if w & ~X:
                continue
            for z in bits(X ^ w):
                D = cl(w | z)
                if rank[D] >= rank[w]+2 and any(
                        D != v != X and D & v == D and v & X == v for v in closed):
                    bad = True
        if not bad:
            continue
        for x,y in combinations(bits(X),2):
            P = cl(x|y)
            if P in singles:
                continue
            if any(cl(P|sum(t)) == X for k in range(3)
                   for t in combinations(bits(X ^ P), k)):
                continue
            if not any(not (z & (x|y)) and cl(P|z) == X for z in closed):
                return U^X,U^P,x,y
    return None


if __name__ == '__main__':
    for line in sys.stdin:
        witness = obstruction(json.loads(line))
        print(json.dumps(witness))
