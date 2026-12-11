"""Supplementary local tests for the height-seven long-line argument.
Run python3 checks_lines.py with Python 3.10+ and assertions enabled.
Only the standard library is used. These are lower-interval and arithmetic
checks, with no assumption that all point frequencies reach one half.
Bits encode points. The local families include their local top. Padding
by three fresh points and ordinary pairs makes each such top proper.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache, reduce
from itertools import combinations, permutations, product
from math import comb
from operator import and_

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def points(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def subsets(mask, size):
    return [sum(bits) for bits in combinations(points(mask), size)]


def contains(mask, subset):
    return mask & subset == subset


class Interval:
    """Enumerate Horn-closed sets and compute rank from strict inclusions."""
    def __init__(self, top, rules):
        self.rows = rows = [w for w in range(top+1) if contains(top,w)
                            and all(not contains(w,p) or contains(w,q) for p,q in rules)]
        self.rank = rank = {0: 0}
        self.core = {}
        for w in rows[1:]:
            smaller = [z for z in rank if contains(w,z)]
            rank[w] = 1 + max(rank[z] for z in smaller)
            covers = []
            for z in reversed(smaller):
                if not any(contains(h,z) for h in covers):
                    covers.append(z)
            self.core[w] = reduce(and_,covers)
        assert rank[top] <= 6 and all(x in rows for x in points(top))
        assert all(a & b in rows for a,b in combinations(rows,2))
        bad = [p for p in subsets(top,2) if p not in rows]
        assert all(rank[self.cl(p)] <= 3 for p in bad)
        assert max(sum(bool(p & x) for p in bad) for x in points(top)) <= 3

    @lru_cache(None)
    def cl(self, p):
        return reduce(and_,(w for w in self.rows if contains(w,p)))

    def minimum(self, p, w):
        return next(k for k in range(7)
                    if any(self.cl(p | t) == w for t in subsets(w ^ p,k)))

    @lru_cache(None)
    def lifts(self, p, w):
        return {z for z in self.rows if not z & p and self.cl(p | z) == w}


def line_rules(c):
    return [(p,c) for p in subsets(c,2)]


def check_inner(f,c,t,h):
    """All long-line pairs at h are missing. Charge only the stated lifts."""
    s = c.bit_count()
    assert f.rank[c] == 2 and f.core[h] == c and f.cl(t) == h
    assert f.minimum(0,h) == 3
    for p in subsets(c,2):
        assert f.minimum(p,h) == 3 and not f.lifts(p,h)
    credit = 0
    b = 0
    for a in points(t):
        r = t ^ a
        pool = {a | z for z in points(c) if a | z in f.rows}
        if r in f.rows:
            pool.add(a)
        else:
            b += 1
        assert pool <= f.lifts(r,h)
        assert f.cl(c | a) in f.lifts(r,h) - pool
        credit += len(pool)
    net = credit - comb(s,2)
    assert net >= (6 if s == 3 else 9) - b
    return b, net


def check_b(f,c,a,used):
    """Track all charged and reserved lifts, including repeated positions."""
    b = f.cl(c | a)
    assert c.bit_count() == 4 and f.rank[b] == 3
    groups = [(p,{a} | {a | z for z in points(c ^ p)}) for p in subsets(c,2)]
    groups.extend((x | a,set(points(c ^ x))) for x in points(c))
    total = 0
    for r,pool in groups:
        assert len(pool) == 3 and pool <= f.lifts(r,b)
        assert used[r,b].isdisjoint(pool)
        used[r,b].update(pool)
        total += len(pool) - 1
    assert total == 20


def check_s(f,c,t):
    for ab in subsets(t,2):
        s = f.cl(c | ab)
        assert s == c | ab and f.rank[s] == 4
        total = F(0)
        for a in points(ab):
            for x in points(c):
                r = x | a
                pool = {(ab ^ a) | z for z in points(c ^ x)}
                assert r in f.rows and len(pool) == 3 and pool <= f.lifts(r,s)
                assert all(z.bit_count() == 2 for z in pool)
                total += F(len(pool),3)
                assert len(pool) - 2*F(len(pool),3) >= 1
        assert total == 8


def rank_five():
    for s in (3,4):
        c = (1 << s) - 1
        t,y = 7 << s, 8 << s
        h,x = c | t, c | t | y
        basic = line_rules(c) + [(t,c)]
        # All graphs on T plus the active point y. Edges force one point in C.
        edges = subsets(t | y,2)
        trials = set()
        for mask in range(1 << len(edges)):
            rules = basic + [(p,1) for i,p in enumerate(edges) if mask >> i & 1]
            f = Interval(x,rules)
            assert (f.rank[h],f.rank[x]) == (5,6)
            b,net = check_inner(f,c,t,h)
            assert net == 3 + 3*s - b - comb(s,2)
            good = [a for a in points(t) if a | y in f.rows]
            trials.add((b,3-len(good)))
            for z in points(c):
                p = z | y
                assert f.minimum(p,x) == 3 and not f.lifts(p,x)
                for a in good:
                    r = t ^ a
                    pool = f.lifts(r,x)
                    assert (y | a) in pool and y not in pool and a not in pool
                    assert f.cl(p | a) in pool and f.cl(p | a).bit_count() >= 3
            if s == 4:
                used = defaultdict(set)
                for a in points(t):
                    check_b(f,c,a,used)
                check_s(f,c,t)
        assert trials == set(product(range(4), repeat=2))
        print(f'Line size {s}, rank-five group with active y: 64 graphs, all 16 (b,k_y) values.')
        if s == 3:
            # Each point on a three-point line can have one extra bad partner.
            worst = 100
            for partners in product((0,*points(t)),repeat=3):
                rules = basic + [(z | a,c) for z,a in zip(points(c),partners) if a]
                f = Interval(h,rules)
                b,net = check_inner(f,c,t,h)
                worst = min(worst,net)
            assert worst == 6
            print('Line size 3, all 64 extra-partner choices into T: minimum net credit 6.')
        else:
            print('Line size 4: checked 20 units per B group and 8 per S group in all 64 graphs.')


def rank_six():
    for s in (3,4):
        c = (1 << s) - 1
        u = 15 << s
        x = c | u
        t,t2 = subsets(u,3)[:2]
        f = Interval(x,line_rules(c) + [(t,x),(t2,x)])
        assert f.rank[x] == 6
        check_inner(f,c,t,x)
        f = Interval(x,line_rules(c) + [(u,c)])
        assert f.rank[x] == 6 and f.core[x] == c and f.minimum(0,x) == 4
        for p in subsets(c,2):
            assert f.minimum(p,x) == 4 and not f.lifts(p,x)
        # Pad with three new points, adding their singletons and all new pairs.
        outer = 7 << x.bit_length()
        rows = set(f.rows) | {w for k in (1,2) for w in subsets(x | outer,k) if w & outer}
        undefined = [p for p in subsets(outer,2) if not any(contains(w,p | x) for w in rows)]
        assert len(undefined) == 3
        gap = comb(s,2) - len(undefined)
        if gap:
            assert gap == 3
            used = defaultdict(set)
            for a in points(u):
                check_b(f,c,a,used)
        print(f'Line size {s}, rank six: d=3 and d=4 checked, residual d=4 cost {gap}.')

    # Two disjoint four-point lines in the same rank-three member. This
    # stresses both possible orientations and multiple a with the same B.
    c,d = 15,240
    rules = line_rules(c) + line_rules(d)
    rules += [(p | a,c | d) for p,q in ((c,d),(d,c)) for a in points(q)]
    f = Interval(c | d,rules)
    used = defaultdict(set)
    for p,q in ((c,d),(d,c)):
        for a in points(q):
            check_b(f,p,a,used)
    assert len(used) == 28 and sum(map(len,used.values())) == 240
    print('Two four-point lines in one rank-three B: 8 groups, all 240 lifts distinct by position.')


def partitions(n,cap):
    if not n:
        yield ()
    for i in range(min(n,cap),0,-1):
        for tail in partitions(n-i,i):
            yield (i,*tail)


def arithmetic():
    count = 0
    for v in range(4,21):
        crosses = [comb(v,2) - sum(comb(j,2) for j in p) for p in partitions(v,v-3)]
        count += len(crosses)
        units = min(crosses)
        assert units == {4:6,5:8}.get(v,3*(v-3))
        for b in range(4):
            for r in range(1,v+1):
                k = min(3*r,9-2*b)
                assert F(3*r+k,2) <= 6-b + F(3*r,2)
                demand = F(5*r+k,2)
                gap = max(0,demand - (9-b+units))
                if gap:
                    assert 6 <= v <= 8 and gap <= F(9-v,2) < 4
                    assert (v+1)*gap/3 <= 4 < 8
        if v <= 9:
            print(f'v={v}: minimum cross count {units}, residual bound {max(0,F(5*v+9,2)-9-units)}.')
    print(f'Checked {count} capped integer partitions for 4 <= v <= 20.')

    # Equality example for the set-pairs argument. All triples of six points.
    triples = subsets(63,3)
    events = Counter()
    for order in permutations(points(63)):
        initial = sum(order[:3])
        assert initial in triples
        events[initial] += 1
    assert len(events) == 20 and set(events.values()) == {36}
    assert F(3*len(events),4) == 15 < 20
    print('Set-pairs equality example: 20 disjoint events, each with 36 of 720 orders.')

    def low(n):
        return 1 + n + comb(n,2)

    def difference(t,g):
        n = t+g
        delta = low(n-1) - F(3*(n-1),2) - low(g-1)
        assert delta == F(t*(2*g+t-1)-3*(n-1),2) and delta > n
        return low(n)-F(3*n,2)-F(t*n,4)+(F(t,4)-2)*delta-1-F(g**3+5*g,6)

    for t in range(8,12):
        values = [difference(t,g) for g in range(6,t)]
        assert min(values) == min(values[0],values[-1]) > 0
        print(f'Rank-three core t={t}: endpoint differences {values[0]}, {values[-1]}.')
    for t in range(3,12):
        for b in range(4):
            degrees = [(0,0,0),(1,1,0),(2,1,1),(2,2,2)][b]
            for k in product(*(range(4-d) for d in degrees)):
                initial = 3-b + sum(t-max(0,i-1) for i in k)
                assert initial >= 3*t-3+b
        g = 6 if t <= 7 else t
        credits = [3*t-3 + (e-3)*(t-3) + comb(g-e,2) for e in range(3,g-2)]
        assert min(credits) >= comb(t,2)
        if t >= 8:
            assert credits[0] == comb(t,2)+3
            assert all(b-a == e-2 for e,(a,b) in enumerate(zip(credits,credits[1:]),3))
    print('Rank-three core lift inequalities checked for 3 <= t <= 11.')


if __name__ == '__main__':
    rank_five()
    rank_six()
    arithmetic()
    print('PASS. Local tests only. No unrestricted claim or frequency hypothesis is tested.')
