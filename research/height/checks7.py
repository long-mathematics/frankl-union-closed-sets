"""Local accounting checks for the height-seven proof with exceptional degree <=3.
Python 3.10+, standard library, no optimization flag. Run python3 checks7.py.

These are finite tests, not an exhaustive search for counterexamples. We impose
the structural conditions used after the rank reduction, not the global frequency
hypothesis. The size bound on a rank-three core in the last case is an input.
A mask encodes a set and a one-bit mask encodes a point. All costs are counted
in twelfths of one unit, including half-units on unavailable joins.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def points(u):
    while u:
        x = u & -u
        yield x
        u ^= x


def subsets(u, k):
    return [sum(v) for v in combinations(points(u), k)]


def inside(a, b):
    return (a & b) == a


def analyze(rows, universe, reverse=False):
    pairs = subsets(universe, 2)
    assert 0 in rows and all(x in rows for x in points(universe))
    assert all(a & b in rows for a, b in combinations(rows, 2))
    assert all((universe ^ z).bit_count() >= 3 for z in rows)
    nonedges = set(pairs) - rows
    assert max(sum(bool(x & p) for p in nonedges) for x in points(universe)) <= 3

    @lru_cache(None)
    def cl(s):
        if s in rows:
            return s
        c = universe
        for z in rows:
            if inside(s, z):
                c &= z
        return None if c == universe else c

    rank = {0: 0}
    covers, core = {}, {}
    for w in sorted(rows - {0}):
        sub = [z for z in rank if inside(z, w)]
        rank[w] = 1 + max(rank[z] for z in sub)
        assert rank[w] <= 6 and (rank[w] > 2 or w.bit_count() <= 2)
        covers[w] = [z for z in sub if not any(z != v and inside(z,v) for v in sub)]
        core[w] = w
        for z in covers[w]:
            core[w] &= z
    assert all(cl(p) is not None and rank[cl(p)] == 3 for p in nonedges)

    lifts = {}
    unused = set()
    for p in pairs:
        for w in rows:
            if inside(p, w):
                lifts[p, w] = set()
        for z in rows:
            if not (z & p):
                w = cl(p | z)
                if w is None:
                    unused.add((p,z))
                else:
                    lifts[p,w].add(z)
        # The exact identity holds without any frequency restriction.
        assert (sum(len(lifts[p,w]) - 1 for w in rows if inside(p,w))
                + sum(r == p for r,z in unused)
                == len(rows) - sum(1 for z in rows for x in points(p) if x & z))

    stats, cost, joincost = Counter(), Counter(), Counter()
    pending = defaultdict(list)
    inner = defaultdict(list)
    missing = [(p,w) for (p,w),values in lifts.items() if not values]
    stats['missing'] = len(missing)

    def ordered(items):
        return sorted(items, reverse=reverse)

    def pay(r,w,z,amount):
        assert z in lifts[r,w]
        cost[r,w,z] += amount

    def list_pay(h,w,s,amount):
        assert rank[h] == 5 and rank[w] == 6 and s & w and not s & h
        assert cl(h | s) == w
        pending[h,w,s].append(amount)

    def edge_pay(edge,amount):
        assert edge in nonedges
        w = cl(edge)
        extra = next(points(w ^ edge))
        assert 0 in lifts[edge,w]
        pay(edge,w,extra,amount)

    for p,w in ordered(missing):
        for h in range(2,5):
            ts = ordered(t for t in subsets(w ^ p,h) if cl(t | p) == w)
            if ts:
                break
        assert ts and h <= rank[w] - rank[cl(p)]
        assert not any(cl(p | t) == w for k in range(2) for t in subsets(w ^ p,k))
        if h == 2:
            t = ts[0]
            q = cl(t)
            x = p & q
            y = p ^ x
            assert t in nonedges and q != w and core[q] == x and x.bit_count() == 1
            pay(t,w,y,12)
            assert cl(p) in lifts[t,w] and cl(p).bit_count() >= 2
            stats['h2'] += 1
            continue
        proper = [t for t in ts if cl(t) != w]
        if h == 3 and proper:
            t = proper[0]
            q = cl(t)
            x = p & q
            y = p ^ x
            assert x.bit_count() == 1 and inside(x,core[q]) and rank[q] in (4,5)
            assert core[q].bit_count() <= rank[q] - 3
            good = ordered(c for c in points(t) if y | c in rows)
            k = 3 - len(good)
            stats[f'proper Q{rank[q]} k{k}'] += 1

            if rank[q] == 5:
                list_pay(q,w,y,9)
                take, amount = 1, 3
            else:
                take, amount = 2, 6
            for c in good[:take]:
                r = t ^ c
                assert cl(r | y) != w and cl(r | c) != w
                assert cl(p | c) in lifts[r,w] and cl(p | c).bit_count() >= 3
                pay(r,w,y | c,amount)
            if k == 3:
                assert sum(bool(y & p0) for p0 in nonedges) == 3
                for c in points(t):
                    edge_pay(y | c,4 if rank[q] == 4 else 1)
            if rank[q] == 4 and k == 2:
                ordinary = [r for r in subsets(t,2) if r in rows]
                stats[f'Q4 k2 bad-in-triple {3-len(ordinary)}'] += 1
                if ordinary:
                    # Split six twelfths equally across one, two or three slots.
                    for r in ordinary:
                        c = t ^ r
                        assert cl(core[q] | c) in lifts[r,q]
                        assert cl(core[q] | c).bit_count() >= 2
                        pay(r,q,c,6 // len(ordinary))
                else:
                    for edge in subsets(t,2):
                        edge_pay(edge,2)
            continue

        stats[f'remaining h{h}'] += 1
        if p & ~core[w]:
            s = ordered(points(p & ~core[w]))[0]
            lower = ordered(z for z in covers[w] if not z & s)
            assert all(rank[z] == 5 and core[z] == p ^ s for z in lower)
            list_pay(lower[0],w,s,12)
        else:
            inner[w].append(p)

    for w, debts in inner.items():
        k = core[w]
        size = k.bit_count()
        stats[f'inner size {size} rank {rank[w]}'] += len(debts)
        if rank[w] == 6 and rank[k] == 2:
            assert len(debts) == 1
            joincost[subsets(universe ^ w,2)[0],w] += 12
            continue
        assert rank[w] == rank[k] + 3 and size <= 5
        t = ordered(t for t in subsets(w ^ k,3) if cl(t) == w)[0]
        required = len(debts)
        for r in subsets(t,2):
            c = t ^ r
            assert cl(k | c) in lifts[r,w] and cl(k | c).bit_count() >= 3
            pool = ([c] if r in rows else []) + [c | z for z in points(k) if c | z in rows]
            for z in pool:
                if required:
                    pay(r,w,z,12)
                    required -= 1
        if required:
            assert required == 1 and rank[w] == 6 and size == 5
            joincost[subsets(universe ^ w,2)[0],w] += 12
            stats['size-five special reserve'] += 1

    for (h,w,s), debts in pending.items():
        assert debts in ([9], [9,9], [12])
        required = sum(debts)
        for t in points(universe ^ w):
            amount = min(6,required)
            joincost[s | t,h] += amount
            required -= amount
        assert not required
        stats['lists'] += 1

    by_slot = Counter()
    for (r,w,z), amount in cost.items():
        assert 0 < amount <= 12 and z in lifts[r,w]
        by_slot[r,w] += amount
    for slot, amount in by_slot.items():
        assert amount <= 12*(len(lifts[slot])-1)
    for slot, amount in joincost.items():
        assert slot in unused and 0 <= amount <= 12
    assert sum(cost.values()) + sum(joincost.values()) == 12 * len(missing)
    assert sum(joincost.values()) < 12 * len(unused)
    return stats


def padded(n, rows):
    # Three fresh points ensure that all maximal rows omit at least three
    # points. All new pairs are closed. Existing lower intervals are unchanged.
    local = (1 << n) - 1
    universe = (1 << (n+3)) - 1
    return rows | {z for k in (1,2) for z in subsets(universe,k) if z & ~local}, universe


def horn(n, rules):
    return {z for z in range(1 << n)
            if all(not inside(lhs,z) or inside(rhs,z) for lhs,rhs in rules)}


def examples():
    x,y,a,b,c,d = 1,2,4,8,16,32
    yield 'two-point witness',4,horn(4,[(a | b,x)])
    for r in (4,5):
        for k in range(4):
            for inside_bad in (range(4) if (r,k) == (4,2) else [0]):
                ts = a | b | c
                rules = [(ts,x if r==4 else x | d)]
                rules += [(y | z,x) for z in list(points(ts))[:k]]
                rules += [(s,x) for s in subsets(ts,2)[:inside_bad]]
                yield f'Q{r} k{k} b{inside_bad}',r+1,horn(r+1,rules)
    yield 'four-point witness',6,{z for z in range(64) if z & x or z.bit_count()<=2}
    yield 'rank-five core',5,horn(5,[(a | b | c,x | y)])
    yield 'rank-six core size 2',6,horn(6,[(a | b | c | d,x | y)])
    for t in (3,4,5):
        k = (1<<t)-1
        ts = 7 << t
        rules = [(z,k) for z in subsets(k,3)] + [(ts,k)]
        if t==5:
            rules += [(s | z,8) for s in points(ts) for z in (1,2,4)]
        yield f'rank-six core size {t}',t+3,horn(t+3,rules)


def small_intervals():
    # Exhaust all four-point intervals with bottom, singletons and top,
    # retaining precisely the structurally admissible ones.
    u = 15
    base = {0,u,*points(u)}
    opts = subsets(u,2)+subsets(u,3)
    for i in range(1 << len(opts)):
        rows = base | {z for j,z in enumerate(opts) if i >> j & 1}
        if any(a & b not in rows for a,b in combinations(rows,2)):
            continue
        triples = rows & set(subsets(u,3))
        if any(not any(p in rows for p in subsets(t,2)) for t in triples):
            continue
        if not triples and not rows & set(subsets(u,2)):
            continue
        # For a nonclosed pair whose closure is the top, rank must equal 3.
        if triples and any(p not in rows and not any(inside(p,t) for t in triples)
                           for p in subsets(u,2)):
            continue
        yield rows


if __name__ == '__main__':
    summary = Counter()
    for index,rows in enumerate(small_intervals(),1):
        summary.update(analyze(*padded(4,rows)))
    print('Admissible four-point intervals:',index)
    print('Missing slots in these intervals:',summary['missing'])
    for name,n,rows in examples():
        stats = analyze(*padded(n,rows))
        alternate = analyze(*padded(n,rows),reverse=True)
        assert alternate['missing'] == stats['missing']
        summary.update(stats)
        print(name, dict(sorted(stats.items())))
    for r in (4,5):
        for k in range(4):
            assert summary[f'proper Q{r} k{k}']
    for b0 in range(4):
        assert summary[f'Q4 k2 bad-in-triple {b0}']
    assert summary['remaining h4'] and summary['size-five special reserve']
    print('PASS. Padded local examples checked with both tie orders.')
    print('No frequency hypothesis or unrestricted height-seven claim is tested.')
