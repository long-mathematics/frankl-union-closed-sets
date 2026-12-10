"""Independent integer replay of selected 13-point and 14-point inputs.

Read two extracted directories as data only. Python 3.10+ and the standard
library suffice. See README.md for hypotheses and the precise scope.
"""

import argparse
import collections
import functools
import gzip
import hashlib
import itertools
import json
import math
import sys
from pathlib import Path


if not __debug__ or sys.flags.optimize:
    raise SystemExit("Verification requires assertions. Use python3 -IB without -O or -OO.")
if sys.version_info < (3, 10):
    raise SystemExit("Python 3.10 or later is required.")


DIR_13 = "13元の最小成員の検算"
DIR_PRIOR = "Frankl予想_外側の元と最小反例/14点以上の検算"
DIR_14 = "Frankl予想_夜の八時間/14点"

# Fingerprints identify the exact compressed inputs. They are not proofs.
DIGESTS = {
    "4": "32e235c9fee9ad324ed9c9a88e7a5e5ba7564b9542397fd738b9714dfdf611e0",
    "5_direct": "e1a9de8b81e4b7d6c0bd92d06cce44935c4e308b53b7e8da4f739713e413eea8",
    "basicmax3": "f32a0e26f04f96c755aca56702c0ffca5676cb64c81e31cd6a8ff091c4198b37",
    "basicmax4": "fb47302250134c74faed438a8c89c499c5c03962e8d64b3b7933f3ff0d148e25",
    "basicmax5": "8f91dde7eda7f03e80b15988e7e137ad2a2f7d2caa2d33df5ae48f148a804394",
    "basicmax6": "3aa6ad6372820eeeab47580d03fcf75f978501158bb17f928928b7e20a50d189",
    "basicmax7": "e2600a16842f1dddcbe835db329e8b31091ae882e5bfc43663d9fc0001bae08f",
    "clean_triples2": "ca00c804f5d04a1bf39fdac71f843345f5ed2fbb73d89464bfba799b51c6cc63",
    "clean_triples3": "adca0cf5e1ef87a53dc6431b322260db1680df8c02ac21fbc44ae9ba7e18fafc",
    "cleanmax8": "de731d3dee71eb8f100d0b884a1086e5b58740a68fb5934d8696803cadfd6f09",
    "cleanmax9": "1610014c181c2fa4f802470177682a6da032268d599b6f3e564dd3caec67f662",
    "disjoint3": "1ea073aef6ea4de6728516c9ee0f720df520b24c5addd810fa043c9c01789d58",
    "disjoint4": "0b8936089ed35a12af7c88d531a027b5aff1ab20c6624e23b51d1461d2b2a3d7",
    "unique10_clean": "b587b051aa6eaf29be6e8fd0e8d125f9bc30c31b5a3bb6e782f0704e0cd21c05",
    "n14_k4_m114": "4feedb4554c6d90110dba2d24a7436ba1458d64c15be1bed5a88bfb057245f80",
    "n14_k5_m114": "e14a640f40a4946a325ab263f12021c858bad3bf8e4c3eadc791090414dd7e6b",
    "n14_k6_m0": "4097f0c082f2dfc8ebf0f25eb9f1a78f389cc35e0fc4fd87e6f2a5abff12b29e",
    "rank5-50": "7e5e1b680c955d984bd70f43cfd18c6e6a750258a7cf13f214aa15e9b687e852",
    "rank5-100": "31233388306addedfda3849e9b9579ec7da74e00ac416106a70b17ab73ee856e",
    "rank5-200": "a344e6bb671e7d81501b22b7338df00cd511d33c856ea9eaca7e27d4348573b7",
    "five-final-moments": "17e90578cd97b6770faaa65c9b88e43ec64a65906c42ac0de221d76b26144402",
    "four-moment-bound": "d73e31a9b1a3370492b6209b91fb855b7a5afca06fc3332cb1fa6a45042e8969",
    "all-four-moment-bound": "629eb7fe73971d16a57dbe686537a22bd5b0d1dd4ea786ab089bed7de9af5854",
}


def reject_noninteger(value):
    raise ValueError(f"Expected an integer, encountered {value!r}")


def load(directory, name):
    path = directory / (name + ".json.gz")
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != DIGESTS[name]:
        raise ValueError(f"Unexpected certificate fingerprint for {path}")
    return json.loads(gzip.decompress(data), parse_float=reject_noninteger,
                      parse_constant=reject_noninteger)


rank = int.bit_count


def sub(mask):
    """All submasks, including zero."""
    x = mask
    while x:
        yield x
        x = (x - 1) & mask
    yield 0


def odd_thirteen():
    """Minimize each six-point fiber directly, replacing the nine archived leaves."""
    results = []
    total = 0
    for j in range(1, 8):
        allowed = {x for x in range(64) if rank(x) + j >= 6}

        def value(x):
            return 3 * rank(x) + 2 * j - 16
        minimum = value(63)
        states = 0

        def visit(f, p, v):
            nonlocal minimum, states
            states += 1
            minimum = min(v, minimum)
            if v + sum((value(x) for x in p - f)) >= minimum:
                return
            while p:
                a = p.pop()
                if a in f:
                    continue
                g = {a} | {a | b for b in f}
                visit(f | g, p.copy(), v + sum((value(x) for x in g - f)))
        visit({63}, {x for x in allowed if value(x) < 0}, minimum)
        assert minimum >= 14 * (j == 7)
        results.append(minimum)
        total += states
    assert results == [4, 6, 6, 5, 6, 9, 14]
    print('13, minimum six, fiber minima', results, 'states', total, flush=True)


def six_fourteen(prior):
    """Check the three 14-point minimum-six leaves using Venn orbit counts."""
    ground = range(16384)
    full = 16383
    t = load(prior, 'n14_k6_m0')
    assert t[:2] == ['split', 455] and t[3][:2] == ['split', 963]
    assert all((rank(m) == 6 for m in (63, 455, 963)))
    assert (rank(455 & 63), rank(963 & 63)) == (3, 2)
    counts = 0

    @functools.cache
    def local(possible, forced, w, constant):
        nonlocal counts

        def extend(h, candidates, score):
            nonlocal counts
            counts += 1
            assert score <= constant
            # Upper bound from choosing all remaining variables of positive weight.
            if score + sum((w[x] for x in candidates if x not in h)) <= constant:
                return
            for j, x in enumerate(candidates):
                if x in h:
                    continue
                if score + sum((w[y] for y in candidates[j:] if y not in h)) <= constant:
                    break
                new = ({x} | {x | y for y in h}) - h
                if new <= possible:
                    extend(h | new, candidates[j + 1:], score + sum((w[y] for y in new)))
        # Use a different ordering from the archive. Any violating family can
        # shrink to the closure of its positive rows with all forced cells. At
        # a leaf all positive rows of this family will have been selected.
        assert all((x | y in forced for x in forced for y in forced))
        if forced <= possible:
            extend(forced, sorted([x for x in possible - forced if w[x] > 0], key=lambda x: -w[x]), sum((w[x] for x in forced)))
    gaps = []
    for anchor, banned, tr in ((455, set(), t[2]), (963, {3}, t[3][2]), (0, {2, 3}, t[3][3])):
        assert tr[0] == 'linear'
        compulsory = {0, 63, full, anchor, 63 | anchor}
        prohibited = {x for x in ground if 1 <= rank(x) <= 5 or (rank(x) == 6 and rank(x & 63) in banned)}
        assert compulsory.isdisjoint(prohibited)
        # Each summand evaluated separately on pointwise set indicators.
        weights = [0] * 16384
        bound = 0
        for m, tag, *p in tr[1]:
            assert type(m) == int and m > 0
            if tag == 'rare':
                bit, = p
                assert bit in ground and rank(bit) == 1
                for x in ground:
                    weights[x] += m if x & bit else -m
                bound -= m
            elif tag == 'stair':
                j, = p
                assert 1 <= j <= 14
                for x in ground:
                    if rank(x) > 14 - j:
                        weights[x] -= m
                bound -= m * j
            elif tag == 'fixed':
                x, y = p
                assert x in ground and y in compulsory
                weights[x] += m
                weights[x | y] -= m
            elif tag == 'clique':
                u, xs = p
                assert u == full and len(xs) == len(set(xs)) and (set(xs) <= set(ground))
                weights[u] -= m
                for i, x in enumerate(xs):
                    weights[x] += m
                    for y in xs[:i]:
                        weights[x | y] -= m
            else:
                s, k, *rest = p
                assert s in ground and k in ground and (not s & k)
                entries = sorted((x for x in ground if x & s == x))
                cells = [x | k for x in entries]
                assert all((cells[x | y] == cells[x] | cells[y] for x in range(len(cells)) for y in range(len(cells))))
                possible = frozenset((i for i, y in enumerate(cells) if y not in prohibited))
                forced = frozenset((i for i, y in enumerate(cells) if y in compulsory))
                if tag == 'free':
                    w, c = rest
                    bound += m * c
                else:
                    assert tag == 'rank' and s in compulsory and k and (rank(s) == 6)
                    a, b, c = rest
                    w = [a - b * rank(x) for x in entries]
                    w[-1] += c
                    c = 0
                    forced |= {len(cells) - 1}
                assert len(w) == len(cells) and all((type(x) == int for x in w))
                local(possible, forced, tuple(w), c)
                for cell, v in zip(cells, w):
                    weights[cell] += m * v
        orbits = collections.Counter()
        for x in ground:
            orbits[rank(x), rank(x & 63), rank(x & anchor), rank(x & anchor & 63)] += weights[x]
        free_bound = sum((weights[x] for x in compulsory))
        for (k, h, g, z), v in orbits.items():
            if k == 0 or k == 14 or (k, h) == (6, 6) or (anchor and ((k, g) == (6, 6) or (k == rank(anchor | 63) and h == g == 6))):
                continue
            if k < 6 or (k == 6 and h in banned):
                continue
            free_bound += min(0, v)
        gaps.append(free_bound - bound)
        assert free_bound > bound
    assert gaps == [14264, 2631839, 795427]
    print('14, minimum six, three gaps', gaps, 'local search states', counts, flush=True)


def trees(small, prior, final):
    """Check the 13-point trees, the 114-member cases, and three 5-set caps."""
    @functools.cache
    def local(possible, forced, w, constant):
        def extend(h, candidates, score):
            assert score <= constant
            if score + sum((w[x] for x in candidates if x not in h)) <= constant:
                return
            for j, x in enumerate(candidates):
                if x in h:
                    continue
                new = ({x} | {x | y for y in h}) - h
                if new <= possible:
                    extend(h | new, candidates[j + 1:], score + sum((w[y] for y in new)))
        # If an inequality fails, closing its positive cells and the required
        # cells still gives a violation. Omitting other cells cannot hurt.
        assert all((x | y in forced for x in forced for y in forced))
        if forced <= possible:
            extend(forced, sorted([x for x in possible - forced if w[x] > 0], key=lambda x: -w[x]), sum((w[x] for x in forced)))

    @functools.lru_cache(14000)
    def cells(s, b):
        return [b | x for x in sorted(sub(s))]
    universe = U = indices = N = triples = None

    def read(label):
        section, name = label.split('/')
        assert section in ('small', 'large')
        folder = small if section == 'small' else prior if name.startswith('n14_') else final
        return load(folder, name)

    def env(n):
        nonlocal universe, U, indices, N, triples
        N = n
        U = (1 << N) - 1
        universe = range(U + 1)
        indices = range(N)
        triples = {a for a in universe if rank(a) == 3}
    fcvals = set()

    def visit(t, anchors, ban=frozenset(), pure=0):
        """Build the stabilizer blocks by iterative bipartition."""
        blocks = {U}
        for mask in (*anchors, pure):
            blocks = ({z & mask for z in blocks} | {z & ~mask for z in blocks}) - {0}
        blocks = sorted(blocks)

        def code(x):
            return tuple((rank(x & b) for b in blocks))
        if t[0] == 'split':
            _, a, l, r = t
            assert a in universe
            profile = code(a)
            orbit = {x for x in universe if code(x) == profile}
            visit(l, (*anchors, a), ban, pure)
            visit(r, anchors, ban | orbit, pure)
            return
        assert t[0] == 'linear'
        floor = rank(anchors[0])
        required = {0, U}
        if pure:
            assert anchors[0] == 7 and (not pure & 7)
            required |= {pure | i for i in range(8)}
        for a in anchors:
            required |= {x | a for x in required}
        unavailable = {x for x in universe if 0 < rank(x) < floor or x in ban or (pure and (not x & 7) and x & ~pure)}
        # Downward propagation of impossible sets via forced unions.
        extra = set()
        for x in unavailable:
            z = 0
            for y in required:
                if x & y == y:
                    z |= y
            extra.update((x ^ v for v in sub(z)))
        unavailable |= extra
        assert required.isdisjoint(unavailable)
        W = [0] * (U + 1)
        # Store constant terms on the mandatory full set.
        for w, tag, *p in t[1]:
            assert type(w) == int and w > 0
            if tag == 'rare':
                x, = p
                assert x in universe and rank(x) == 1
                W[U] += w
                for a in universe:
                    W[a] += w if x & a else -w
            elif tag == 'fixed':
                x, y = p
                assert y in required
                W[x] += w
                W[x | y] -= w
            elif tag == 'pair':
                x, y = p
                W[x] += w
                W[y] += w
                W[x | y] -= w
                W[U] -= w
            elif tag in ('rank', 'rankvec', 'free', 'anchored'):
                s, b, *params = p
                assert not s & b and s | b in universe
                vs = cells(s, b)
                possible = frozenset((i for i, v in enumerate(vs) if v not in unavailable))
                if tag == 'free':
                    co, c = params
                    W[U] -= w * c
                    must = frozenset()
                else:
                    assert s in required
                    c = 0
                    must = frozenset((i for i, v in enumerate(vs) if v in required or v == s | b))
                    if tag == 'anchored':
                        co, = params
                    if tag == 'rankvec':
                        vv, = params
                        co = [vv[rank(i)] for i in range(len(vs))]
                    if tag == 'rank':
                        a, d, e = params
                        co = [a - d * rank(i) for i in range(len(vs))]
                        co[-1] += e
                assert len(co) == len(vs) and all((type(x) == int for x in co))
                local(possible, must, tuple(co), c)
                for x, j in zip(vs, co):
                    W[x] += w * j
            elif tag in ('stair', 'upper-stair'):
                x, marked, j = p if tag == 'upper-stair' else (0, 0, p[0])
                assert marked == 0 and 1 <= j <= N + 1 - rank(x)
                W[x] += w * j
                for y in sub(U ^ x):
                    if rank(y) < j:
                        W[U ^ y] -= w
            elif tag in ('clique', 'cpair', 'root-clique'):
                if tag == 'cpair':
                    a, b, q = p
                    xx = [a, b]
                elif tag == 'clique':
                    q, xx = p
                else:
                    b, q, xx = p
                assert len(xx) == len(set(xx)) >= 2
                for a in xx:
                    assert a in universe and any((a | y == q for y in required))
                    W[a] += w
                W[q] -= w
                if tag == 'root-clique':
                    assert all((x | y == b for x, y in itertools.combinations(xx, 2)))
                    W[b] -= w * (len(xx) - 1)
                else:
                    for x, y in itertools.combinations(xx, 2):
                        W[x | y] -= w
            elif tag == 'fc':
                x, k, u = p
                n = rank(x)
                assert x in universe
                if k == 3:
                    assert u == n // 2 and n >= 4
                else:
                    assert u == {(4, 5): 4, (4, 6): 6, (4, 7): 9, (4, 8): 11, (5, 7): 13, (6, 8): 25}[k, n]
                fcvals.add((k, n, u))
                W[U] -= w * u
                for y in sub(x):
                    if rank(y) == k:
                        W[y] += w
            elif tag == 'sizecap':
                assert CAP == 114 and p == [114]
                W[U] -= w * 114
                for x in universe:
                    W[x] += w
            elif tag == 'uptrace':
                s, x, y = p
                assert s in required and rank(s) == 3 and (x & y == x) and (y & s == y)
                W[U ^ s | x] += w
                W[U ^ s | y] -= w
            elif tag == 'maxpure':
                s, pairs = p
                assert PURE and N == 13 and (s in required) and (rank(s) == 3)
                assert {x for x, y in pairs} == {z for z in sub(U ^ s) if rank(z) >= 8}
                W[U] += w
                for x, y in pairs:
                    assert y & s == y
                    W[x | y] -= w
            elif tag == 'root-neighbors':
                b, = p
                assert b in universe and b > 0
                for i in indices:
                    if 1 << i & b:
                        W[b ^ (1 << i)] += w
                W[b] -= w * (rank(b) - 1)
                W[U] -= w
            elif tag in ('smallcap', 'smallfloor'):
                assert N == 14 and floor == 5
                if tag == 'smallcap':
                    assert p == [5, 5, CAP]
                    W[U] -= w * CAP
                    tau = 1
                else:
                    a, u = p
                    assert a == 5 and u - 1 in previous
                    W[U] += w * u
                    tau = -1
                for a in universe:
                    if rank(a) == 5:
                        W[a] += tau * w
            else:
                raise ValueError(tag)
        weights = collections.Counter()
        # Orbit averages are constant since ban decisions, pure and anchors
        # are preserved by all point permutations that fix our blocks.
        for a in universe:
            if W[a] and a not in required and (a not in unavailable):
                weights[code(a)] += W[a]
        gap = sum((W[a] for a in required)) + sum((min(0, v) for v in weights.values()))
        assert gap > 0, (anchors, ban, gap)
        scores.append(gap)

    expected = iter([
        (22, 181940), (33, 28834), (5, 468738), (115, 14802),
        (14, 123852), (7, 273747), (16, 13482), (91, 11592),
        (19, 60985), (55, 12599), (103, 35511), (105, 65976)
    ])

    def report(label):
        assert (len(scores), min(scores)) == next(expected)
        print(label, 'leaves', len(scores), 'min gap', min(scores), 'FC inputs (rank, ground, cap)', sorted(fcvals), flush=True)
        scores.clear()
        fcvals.clear()
    # The complete family contains the empty set and the full ground set.
    # Along a branch, extra members or entire forbidden orbits
    # restrict the candidates. Never assume that the family itself is invariant.
    scores = []
    CAP = 0
    PURE = False
    env(13)
    for k, p in [(5, '5_direct'), (4, '4')]:
        visit(read('small/' + p), ((1 << k) - 1,))
        report('13, minimum ' + str(k))
    for i in range(3, 8):
        visit(read('small/basicmax' + str(i)), (7,), pure=((1 << i) - 1) << 3)
    report('small pure')
    # From this point every triple has maximum pure base of size at least eight.
    PURE = True
    for i in (8, 9, 10):
        p = 'cleanmax' + str(i) if i < 10 else 'unique10_clean'
        visit(read('small/' + p), (7,), triples - {7}, ((1 << i) - 1) << 3)
    report('one triple')
    for j in (2, 3):
        shapes = set()

        def signature(a):

            def describe(p):
                c = collections.Counter((sum(((s >> i & 1) << l for l, s in enumerate(p))) for i in indices))
                return tuple((c[i] for i in range(1 << len(p))))
            return min((describe(p) for p in itertools.permutations(a)))
        # Enumerate every triple by fixing the first two up to intersection.
        for k in (0, 1, 2):
            a = (7, (1 << 3) - 1 << 3 - k)
            if j == 2:
                shapes.add(signature(a))
            else:
                for y in triples - set(a):
                    shapes.add(signature(a + (y,)))
        for a, t in read('small/clean_triples' + str(j)):
            assert len(a) == len(set(a)) == j and set(a) <= triples
            shapes.remove(signature(a))
            if t == ['FC3']:
                assert j == 3 and rank(a[0] | a[1] | a[2]) <= 5
            elif t == ['disjoint']:
                assert j == 3 and rank(a[0] | a[1] | a[2]) == 9
            else:
                visit(t, tuple(a), triples - set(a) if j == 2 else set())
        assert not shapes
        report('triple collections ' + str(j))
    for j in (3, 4):
        a = tuple((7 << 3 * i for i in range(j)))
        visit(read('small/disjoint' + str(j)), a, triples - set(a))
    report('disjoint')
    # The 14-point inputs below need no pure-base argument.
    env(14)
    CAP = 114
    for k in (4, 5):
        visit(read('large/n14_k' + str(k) + '_m114'), ((1 << k) - 1,))
        report('14, 114, min ' + str(k))
    previous = []
    for CAP in (50, 100, 200):
        visit(read('large/rank5-' + str(CAP)), (31,))
        report('14, five cap ' + str(CAP))
        previous.append(CAP)
    assert next(expected, None) is None


def moments(final):
    """Rebuild all supported moment inequalities with exact integer coefficients."""
    U = 16383
    ground = range(16384)

    @functools.cache
    def fc(k, n):
        if k == 3:
            return n // 2
        table = {(4, 5): 4, (4, 6): 6, (4, 7): 9, (4, 8): 11, (5, 7): 13, (6, 8): 25}
        if (k, n) in table:
            return table[k, n]
        if k == 4 and n > 8 or (k in (5, 6) and n > k + 2):
            return n * fc(k, n - 1) // (n - k)
        return math.comb(n, k)

    @functools.cache
    def profile(n, j):
        """Track the two sizes and intersection by powers of x, y and z."""
        # Multiply j factors 2xy(z-1) and n-2j factors (1+x+y+xyz).
        poly = {(0, 0, 0): 1}
        for offset in range(n - j):
            terms = [(1, 1, 1, 2), (1, 1, 0, -2)] if offset < j else [(0, 0, 0, 1), (1, 0, 0, 1), (0, 1, 0, 1), (1, 1, 1, 1)]
            q = collections.Counter()
            for (a, b, h), c in poly.items():
                for x, y, z, w in terms:
                    q[a + x, b + y, h + z] += w * c
            poly = q
        tab = collections.defaultdict(list)
        for (a, b, h), c in poly.items():
            if c:
                tab[a, b].append((((1 << a) - 1, ((1 << b) - 1) << (a - h)), c))
        return tab

    def key(rows):
        rows = set(rows) - {0, U}
        assert len(rows) <= 3
        if not rows:
            return ()
        if any((rank(a) < floor for a in rows)):
            return None
        # Only the 98 bound assumes at most two triples, pairwise disjoint.
        if floor == 3:
            triples = [a for a in rows if rank(a) == 3]
            if len(triples) > 2 or (len(triples) == 2 and triples[0] & triples[1]):
                return None
        if len(rows) == 3:
            a, b, c = sorted(rows, key=rank)
            if a | b == c:
                rows.remove(c)
        if len(rows) == 1:
            return (rank(next(iter(rows))),)
        if len(rows) == 2:
            a, b = rows
            return (*sorted((rank(a), rank(b))), rank(a & b))
        # Number of points in each of seven possible nonempty intersections
        # determines all Venn sizes by inclusion/exclusion. Name-free signature
        # by sorting pairs (row size, size of intersection of other two).
        a, b, c = rows
        return (*sorted(((rank(a), rank(b & c)), (rank(b), rank(a & c)), (rank(c), rank(a & b)))), rank(a & b & c))

    @functools.cache
    def local(allow, must, coef):
        positive = {x for x in allow if coef[rank(x)] > 0}
        assert all((x | y in must for x in must for y in must))

        def rec(f, p):
            assert sum((coef[rank(x)] for x in f)) <= 0
            while p:
                a = p.pop()
                if a not in f:
                    g = f | {a} | {x | a for x in f}
                    if g <= allow:
                        rec(g, p.copy())
        if must <= allow:
            rec(must, set(positive))

    def ordinary(tag, args, pos, neg):
        fixed = {0, U}
        for y in pos:
            fixed |= {a | y for a in fixed}
        if tag == 'rare':
            bit, = args
            assert rank(bit) == 1
            for a in ground:
                yield (a, 1 if a & bit else -1)
            yield (U, 1)
        elif tag in ('fixed', 'pair'):
            a, b = args
            yield (a, 1)
            yield (a | b, -1)
            if tag == 'fixed':
                assert b in fixed
            else:
                yield (b, 1)
                yield (U, -1)
        elif tag in ('stair', 'upper-stair'):
            a, j = args if tag == 'upper-stair' else (0, args[0])
            assert 1 <= j <= 15 - rank(a)
            yield (a, j)
            for b in ground:
                if b & a == a and rank(b) >= 15 - j:
                    yield (b, -1)
        elif tag in ('upper', 'nonnegative'):
            if tag == 'upper':
                yield (args[0], 1)
                yield (U, -1)
            else:
                yield (args[0], -1)
        elif tag in ('fc', 'fc-root'):
            a, k, *bb = args
            n = rank(a)
            assert k < n and 3 <= k and (bb[-1] == fc(k, n))
            if tag == 'fc-root':
                assert bb[0] == fc(k, n - 1)
                yield (a, bb[0] - bb[1])
            yield (U, -bb[0])
            for b in ground:
                if b & a == b and rank(b) == k:
                    yield (b, 1)
        elif tag in ('rank', 'rankvec'):
            S, B, *p = args
            assert S in fixed and B and (not B & S)
            r = rank(S)
            if tag == 'rank':
                a, b, e = p
                co = [a - b * i for i in range(r + 1)]
                co[-1] += e
            else:
                co, = p
            assert len(co) == r + 1
            seq = sorted((t for t in ground if t & S == t))
            cells = [B | t for t in seq]
            am = frozenset((i for i, v in enumerate(cells) if rank(v) >= floor and v not in neg))
            m = frozenset((i for i, v in enumerate(cells) if v in fixed or v == S | B))
            local(am, m, tuple(co))
            for a, t in zip(cells, seq):
                yield (a, co[rank(t)])
        elif tag == 'small':
            assert floor == 3 and args == ['hi', 2]
            yield (U, -2)
            for t in ground:
                if rank(t) == 3:
                    yield (t, 1)
        elif tag == 'total':
            assert args == ['hi', 16384]
            yield (U, -16384)
            for t in ground:
                yield (t, 1)
        else:
            raise ValueError(tag)
    for floor, k, file in [(5, 5, 'five-final-moments'), (4, 4, 'four-moment-bound'), (3, 4, 'all-four-moment-bound')]:
        D = load(final, file)
        assert D['kind'] == 'q' and D['scale'] > 0
        assert D.get('rank', 5) == floor and D.get('objective-rank', floor) == k
        assert len(D['rows']) == {5: 787, 4: 676, 3: 1118}[floor]
        residual = collections.Counter({(k,): math.comb(14, k) * D['scale']})
        for (p, n, (tag, *args)), w in D['rows']:
            assert all((t in ground for t in p + n)) and type(w) == int and (w > 0)
            if not tag.endswith('psd'):
                # Multiply by the event and expand inclusion-exclusion.
                for a, c in ordinary(tag, args, p, n):
                    assert a in ground and type(c) == int
                    if c:
                        for t in range(1 << len(n)):
                            r = key([a, *p, *(x for i, x in enumerate(n) if t >> i & 1)])
                            if r is not None:
                                residual[r] -= (-1) ** rank(t) * w * c
                continue
            assert not p and (not n)
            row = collections.Counter()
            if tag == 'moment-psd':
                d, ranks, coeff = args
                assert len(ranks) == len(coeff) and 0 <= 2 * d <= 14
                assert all(0 <= j <= 14 for j in ranks)
                for (i, a), (j, b) in itertools.product(zip(ranks, coeff), repeat=2):
                    for cells, q in profile(14, d)[i, j]:
                        row[key(cells)] += a * b * q
            else:
                assert tag == 'localized-psd'
                m, u, v, present, idx, coef = args
                assert 0 <= 2 * u <= m <= 14 and 0 <= 2 * v <= 14 - m
                assert type(present) is bool
                assert all(0 <= i <= m and 0 <= k - i <= 14 - m for i in idx)
                assert len(coef) == len(idx) + int(u == v == 0)
                B = (1 << m) - 1
                c = list(zip(idx, coef))
                if u == v == 0:
                    c.append((None, coef[-1]))
                assert len(c) == len(coef)
                for (i, a), (j, b) in itertools.product(c, repeat=2):
                    for (x, y), r in profile(m, u)[i or 0, j or 0]:
                        for (z, t), s in profile(14 - m, v)[0 if i is None else k - i, 0 if j is None else k - j]:
                            A = x | z << m
                            C = y | t << m
                            row[key([A, C, B])] += (1 if present else -1) * a * b * r * s
                            if not present:
                                row[key([A, C])] += a * b * r * s
            # Discard impossible events before normalizing a signed square.
            row.pop(None, None)
            div = math.gcd(*row.values())
            assert div > 0
            for k0, c in row.items():
                residual[k0] += w * (c // div)
        upper = residual.pop((), 0) + sum((max(x, 0) for x in residual.values()))
        print(file, 'rows', len(D['rows']), 'upper', upper, '/', D['scale'], 'integer cap', upper // D['scale'], flush=True)
        assert upper // D['scale'] == {5: 194, 4: 93, 3: 98}[floor]
        assert upper == D['upper']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root13", type=Path, help="extracted 13/frankl-13 directory")
    parser.add_argument("root14", type=Path, help="extracted 14 directory")
    args = parser.parse_args()
    small = args.root13 / DIR_13
    prior = args.root14 / DIR_PRIOR
    final = args.root14 / DIR_14
    for directory in (small, prior, final):
        if not directory.is_dir():
            parser.error(f"Expected directory {directory}")
    odd_thirteen()
    six_fourteen(prior)
    moments(final)
    trees(small, prior, final)
    print("PASS for the listed inputs under the hypotheses in README.md.")


if __name__ == "__main__":
    main()
