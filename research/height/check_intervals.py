"""Finite checks of the combinatorics, independent of the majority assumption.
Bit mask encoding. Run with Python 3.10+ and assertions enabled.
"""
from itertools import combinations
from fractions import Fraction
from collections import Counter, defaultdict

if not __debug__:
    raise RuntimeError("Use Python without -O.")


def points(x):
    while x:
        y = x & -x
        yield y
        x ^= y


def subs(x, k):
    return [sum(z) for z in combinations(points(x), k)]


def closure_system(U, rows):
    assert U in rows and 0 in rows
    assert all(a & b in rows for a in rows for b in rows)
    cl = [U] * (U + 1)
    for a in range(U + 1):
        for z in rows:
            if a & z == a:
                cl[a] &= z
        assert cl[a] in rows
    rank = {0: 0}
    for a in sorted(rows - {0}):
        rank[a] = 1 + max(rank[b] for b in rank if b & a == b)
    return cl, rank


def line_intervals(U):
    # All pairs are closed. The optional proper rows have size three or four.
    base = {x for x in range(U+1) if x.bit_count() <= 2} | {U}
    opts = subs(U, 3) + subs(U, 4)
    for mask in range(1 << len(opts)):
        rows = base | {s for i,s in enumerate(opts) if mask >> i & 1}
        if all(a & b in rows for a,b in combinations(rows,2)):
            yield rows


def examine(U, rows, stats):
    cl, rank = closure_system(U, rows)
    assert rank[U] <= 5
    lifts = {p:{z for z in rows if not z & p and cl[z | p] == U}
             for p in subs(U,2)}
    assignments = defaultdict(list)
    for p in lifts:
        if lifts[p]:
            continue
        stats['missing at the upper member'] += 1
        assert rank[U] == 5
        targets = {}
        for T in subs(U ^ p,3):
            if cl[p|T] == U:
                assert cl[T] & p
                for r in subs(T,2):
                    targets[r] = cl[p | (T ^ r)]
        assert len(targets) >= 3
        for r,Y in targets.items():
            assert Y in lifts[r] and rank[Y] == 3
            assert any(rank[z] == 2 for z in lifts[r])
            assignments[r,Y].append((p,len(targets)))
    for (r,Y),items in assignments.items():
        stats['groups of size ' + str(len(items))] += 1
        shared = U
        for p,num in items:
            shared &= p
            assert num >= 1 + 2*(Y ^ p).bit_count() > len(items)
        assert shared
        assert sum(Fraction(1,num) for p,num in items) < 1
    stats['intervals'] += 1


def examples():
    # P = cl(x,y) = {x,y,w}, Q = cl(a,b) = {a,b,x}.
    x,y,w,a,b = 1,2,4,8,16
    U=31
    rows={z for z in range(32)
          if not ((z & x and z & y and not z & w) or
                  (z & a and z & b and not z & x))}
    cl,rk = closure_system(U,rows)
    P,Q = cl[x|y],cl[a|b]
    assert rk[P] == rk[Q] == 3 and rk[U] == 5
    assert max(rk[cl[p]] for p in subs(U,2)) <= 3
    assert not any(cl[P|z]==U for z in rows if not z & (x|y))
    assert all(cl[Q|z]==U and not z & (a|b) for z in [P,y])
    print("Rank-three transfer example passed")
    # Section 8. Check just the indicated interval below X.
    X=63
    rows={z for z in range(X+1) if z&1 or z.bit_count()<=2}
    cl,rk = closure_system(X,rows)
    assert rk[X]==6
    counts=Counter(sum(1 for z in rows if not z&p and cl[z|p]==X)
                   for p in subs(X,2))
    assert counts=={0:5,1:10}
    print("Rank-six obstruction: 5 missing pairs and 10 with one lift")


if __name__ == '__main__':
    stats=Counter()
    for family in line_intervals(31):
        examine(31, family, stats)
    assert stats['groups of size 2'] > 0
    print("All five-point intervals containing all pairs and singletons")
    print(dict(sorted(stats.items())))
    examples()
