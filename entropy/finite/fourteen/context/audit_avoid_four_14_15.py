"""Independent semantic audit of the 14-point avoidance archive and transfer to 15.
Run with Python 3.10+ and NumPy. Supply the path to avoid-four14.zip as argv[1].
Loads data only, no code from the archive or the investigators' proof package.

Assumes the trace, rarity and marked-base arguments in avoid-four14.md, Frankl
for at most 12 points, and Renaud's frequency minima (1991, p.282). Rebuilds
all required consequences of those arguments as a set of admissible row
signatures without assuming the author's ordering or indexing of inequalities.
An outer C node adds one assumption to each of its two children.
All leaf arithmetic uses unbounded Python integers. NumPy int64 is used only
for matching small input coefficients and constructing the admissible rows.
The affine case holds in any exterior dimension >=10. For dimension 12 it
implies u>=13, so only the u=13 matrices need to transfer. A certificate
marking e=10 or 11 exterior points may treat the extra 12-e maximal bases
as ordinary, subject to two qualifications. All unrestricted exact dimension
caps are removed. Instead bound the conditional join rows from the number of
missing-p bases or the frequency of p. In path (13,0), mark 9 of the 10
unselected coordinates so that retained counts >=6 imply actual counts >=7
for both C classes. Omit an element in every class of size exactly 6.
Two such subsets of 10 intersect. Thus both conditional mask capacities are
unchanged at 8. See the specific checks at the C and join rows.
This is a check of this particular archive, not a verifier for arbitrary input.
"""
import zipfile, gzip, json, numpy as np, itertools, collections
import hashlib, sys
if not __debug__:
    raise RuntimeError('Run this checker without -O.')
z = zipfile.ZipFile(sys.argv[1] if len(sys.argv) > 1 else 'avoid-four14.zip')
meta = json.loads(z.read('manifest.json'))

def elems(h):
    return [i for i in range(8) if h >> i & 1]

def ok(h, a):
    return all((h >> (a | b) & 1 for b in elems(h)))
# Trace occupancies are eight-bit integers. The dictionary values are stabilizers.
ts = {h: sum((2 ** a for a in range(8) if ok(h, a))) for h in range(128, 256) if all((ok(h, a) for a in elems(h)))}
assert len(ts) == 90

def can(h):
    return min((sum((2 ** sum((1 << p[j] for j in range(3) if x >> j & 1)) for x in elems(h))) for p in itertools.permutations(range(3))))
reps = {can(h) for h in ts if h % 2}
assert reps == set(map(int, meta['u13'])) and len(reps) == 14
# Minima of 3 times the three-point rarity sum plus exterior rarity.
for p, P, v in [(0, 0, 2), (0, 1, -8), (1, 0, 8), (1, 1, 0)]:
    assert min((3 * sum((2 * x.bit_count() - 3 for x in elems(h))) + (2 * p - 1) * h.bit_count() for h in ts if h % 2 == P)) == v

def decode(a):
    assert all(((type(x) is int or x is None) and type(r) is int and (r > 0) for x, r in a))
    return [x for x, r in a for j in range(r)]

def asint(x):
    return np.asarray(x, dtype='i8')

def ids(x):
    return frozenset(np.flatnonzero(x))

def branches(a, c=()):
    if a[0] == 'E':
        yield (a[1], c)
    else:
        op, (env, mask, d), x, y = a
        assert op == 'C' and env & 129 == 129
        yield from branches(x, c + ((0, env, mask, d),))
        yield from branches(y, c + ((1, env, mask, d),))
# e>=13 gives u>=14. The affine inequality also excludes u<=12 at e=12.
assert 23 * 13 - 22 * 13 < 30 and 23 * 12 - 22 * 12 < 30
# Check any pair of size-six classes has a common coordinate to omit.
classes = list(itertools.combinations(range(10), 6))
assert all(set(a).intersection(b) for a in classes for b in classes)
cnt = collections.Counter()
cases = set()
assert meta['ground'] == 14 and meta['exterior'] == 11 and (len(meta['cases']) == 35)
for f, rec in meta['cases'].items():
    assert hashlib.sha256(z.read('original/' + f)).hexdigest() == rec['sha256']
    d = json.loads(gzip.decompress(z.read('original/' + f)))
    aff = 'a' in d
    path = tuple(d.get('path') or ())
    k = 1 if aff else len(path) or 2
    full = 2 ** k - 1
    peak = d.get('peak')
    peak2 = d.get('peak2')
    u = d['cap']
    e = d['exterior']
    cap = 72 * u - 109
    assert e in [10, 11] and (not path or e == 11)
    assert not any((d.get(t) for t in ('missing', 'N_bound', 'N_floor', 'reserved', 'ground_rank')))
    if aff:
        assert meta['affine'] == f and d['universal'] and ((d['lower'], u, e, d['a'], d['q'], d['b'], d['mincols']) == (1, 10, 10, 23, 22, 30, 10))
    else:
        assert d['lower'] == u and (u == 12 and meta['u12'] == f and (e == 11) or (u == 13 and f in meta['u13'][str(peak)]))
    cnt['outer'] += len(rec['linear']) - 1
    cases.add((u, peak, peak2, path))
    # Include every possible occupied base type, regardless of whether it is realized.
    if aff:
        cols = {(g, h) for h, E in ts.items() for g in range(4) if g < 3 or E == 255}
    else:
        cols = {(g, i, m, h) for h, E in ts.items() for g, i, m in [*(('plain', -1, t) for t in range(full + 1)), *(('mark', t, full ^ 1 << t) for t in range(k)), ('later', k, full), ('top', -1, full)] if g != 'top' or E == 255}
    br = list(branches(d['proof'])) if 'proof' in d else [(d['tree'], ())]
    assert len(br) == len(rec['linear'])
    for (tree, cond), filename in zip(br, rec['linear']):
        a = json.loads(z.read(filename))
        c = a['columns']
        assert len(c) == len(cols) and set(map(tuple, c)) == cols and (tree == a['tree'])
        h = asint([x[-1] for x in c])
        n = asint([int(t).bit_count() for t in h])
        E = asint([ts[t] for t in h])
        g = np.array([x[0] for x in c])
        top = g == (3 if aff else 'top')
        later = g == (2 if aff else 'later')
        mark = later & False if aff else g == 'mark'
        r = asint([1 if aff else x[1] for x in c])
        m = asint(g != 0) if aff else asint([x[2] for x in c])
        b = [m >> j & 1 for j in range(k)]
        P = h & 1
        N = P * (1 - b[0])
        l, up = map(decode, a['bounds'])
        assert l == list(asint(~mark & (m == 0) & (h == 129)))
        if aff:
            assert up == [1 if v else None for v in top]
        else:
            U = np.minimum(cap // n, np.where(top | mark, 1, np.where(later, e - k, cap)))
            U = np.minimum(U, np.where(N, u + 1, cap))
            if peak:
                U[(N > 0) & (h & ~peak != 0)] = 0
            if peak2:
                U[(P > 0) & (m & 3 == 0) & (h & ~peak2 != 0)] = 0
            assert up == list(U)
        # Marks are actual sets of columns. Each activation requires a positive count.
        M = {int(t): frozenset(v) for t, v in a['marks'].items()}
        valid = set()
        for t, v in a['marks'].items():
            assert all((type(index) is int for index in v)) and len(M[int(t)]) == len(v)

        def le(x, y, J=None):
            valid.add((asint(x).tobytes(), y, None if J is None else ids(J)))

        def eq(x, y):
            le(x, y)
            le(-asint(x), -y)
        for A in M.values():
            assert A and min(A) >= 0 and (max(A) < len(c))
            J = np.zeros(len(c), dtype='i8')
            J[list(A)] = 1
            le(-J, -1, J)
        # Unique top, full trace at union of pure bases, rarity and allowed ordering.
        eq(top, 1)
        le(-asint((m == full) & (h == 255)), -1)
        for j in range(k):
            le((2 * b[j] - 1) * n, -1)
        for j in range(3):
            positive = asint([sum((t >> j & 1 for t in elems(H))) for H in h])
            le(2 * positive - n, -1)
            if j and (not peak):
                le(prev - positive, 0)
            prev = positive
        if aff:
            # Universal affine case. The metadata cap does not constrain any counts.
            le(-N, -2)
            le(-asint(later), -9)
            le(23 * N - 22 * later, 74)
        else:
            # Fixed u. Leave unselected exterior markers in the ordinary group.
            eq(later, e - k)
            eq(N, u + 1)
            le(2 * N - P, 0)
            for j in range(k):
                eq(mark & (r == j), 1)
            if peak:
                le(-N * (h == peak), -1 - (peak == 129))
                le(-asint((h == peak) & (m == full - 1)), -1)
            if peak2:
                le(-asint((h == peak2) & (m == full - 3)), -1)
            if path:
                for j, t in enumerate(path):
                    eq(P * (m % (2 << j) == 0), t + 1)
                    for i in range(j + 1, k):
                        le(P * (m % (1 << j) == 0) * (b[i] - b[j]), 0)
            else:
                le(P * (b[1] - b[0]), 0)
                le(N * (1 - 2 * b[1]), 0)
            le(-N * b[1], -8)
            # Split on how many later maximal bases have stabilizer contained in env.
            for right, env, mask, t in cond:
                # Retained count >=6 forces actual count >=7 in dimension 12.
                assert e == 11 and k == 2 and t == 6 and mask == 0
                assert path == (13, 0) and env in (253, 251)
                assert 2 ** (e - k - t) == 2 ** (12 - k - 7) == 8
                if right:
                    le((m == mask) & (top | (h & ~env != 0)), 2 ** (e - k - t))
                else:
                    le(later & (E & ~env == 0), t - 1)
            proper = later | mark & (r > 0)
            pos = proper | top
            for q in range(1, 9):
                # Heavy pure bases, parity bonus and extra weight of their union.
                fun = lambda x: np.clip(2 * x - q, 0, q)
                rhs = fun(2) - q - 1
                row = P * fun(n) - n
                for zeta in (0, 2 * (8 - q)):
                    le(row, rhs - zeta)
                    for s in range(3, q):
                        le(row, rhs - zeta - q + abs(2 * s - q), (P == 1) & (n == s))
                # Occurrences below p, plus marked bases above p except at most one of them.
                base = n * (2 * pos - 1) - 2 * N * np.maximum(0, q - n)
                delta = 2 * max(0, q - 2)
                corr = 2 * max(0, (peak or 0).bit_count() - q)
                le(base, 15 - 16 * q - delta)
                le(base, 15 - 16 * q - delta - corr)
                le(base + q * N, 15 - delta)
                for t in range(2, 9):
                    le(base - 2 * proper * np.maximum(0, n - t), 2 * t - 1 - delta - corr - 16 * q)
            # A witness of the first type forces every second type to have a join witness.
            for tag, ma, ha, mb, hb in d.get('join_rows', []):
                assert tag == 'union' and 128 <= ha < 256 and (128 <= hb < 256)
                # p absent gives at most (u+1)+(4u-8) bases. With p
                # present, at most (cap-1)/2 occurrences and two per base.
                assert e == 11 and u == 13 and hb.bit_count() >= 2
                assert max(u + 1 + 4*u - 8, (cap - 1)//4) <= 2 ** (e - k)
                join = sum((1 << x for x in {i | j for i in elems(ha) for j in elems(hb)}))
                le(((m == mb) & (h & hb == hb)) - (2 ** (e - k) if e == 11 else cap) * ((m == ma | mb) & (h & join == join)), 0, (m == ma) & (h & ha == ha))
        # Conditional lower bounds obtained from a minimal realized marked base.
        for env in range(129, 256, 2):
            out = h & ~env != 0
            fit = E & ~env == 0
            for j in range(k):
                if not aff:
                    le((b[j] == 0) & out, 0, mark & (r == j) & fit)
            for i in range(k + 1):
                J = (mark | later) & (r >= i) & fit
                if not np.any(J):
                    continue
                inside = ~(top | out | J) & (m & ~np.bitwise_or.reduce(m[J]) == 0)
                le(n * (1 - 2 * inside), 2 * n[J].max() - 1, J)
                for j in range(min(i, k - 1) + 1):
                    src = P * (m % (1 << j) == 0)
                    le(src * (1 - b[j] - inside), src[J].max(), J)
        # Validate each stored row and condition by coefficient matching.
        rows = {}
        for v, (a0, rhs, t) in a['rows'].items():
            co = asint(decode(a0))
            need = None if t is None else M[t]
            assert type(rhs) is int and all((type(t) is int for t in decode(a0))) and (len(co) == len(c))
            assert (co.tobytes(), rhs, need) in valid, (filename, v, rhs, t, a0[:12])
            rows[int(v)] = (co.astype(object), rhs, need)

        # Combine rows and minimize the resulting linear form over the current box.
        def walk(node, l, u, active):
            kind = node[0]
            cnt[kind] += 1
            if kind == 'B':
                assert any((y != None and x > y for x, y in zip(l, u)))
                return
            assert all((y is None or x <= y for x, y in zip(l, u)))
            if kind == 'R':
                _, j, x, y = node
                U = u.copy()
                for a in M[j]:
                    U[a] = 0
                walk(x, l, U, active)
                walk(y, l, u, active + [M[j]])
            elif kind == 'I':
                _, j, t, x, y = node
                assert type(t) == int and 0 <= j < len(l) and (l[j] <= t) and (u[j] == None or u[j] > t)
                U = u.copy()
                L = l.copy()
                U[j] = t
                L[j] = t + 1
                walk(x, l, U, active)
                walk(y, L, u, active)
            else:
                assert kind == 'L'
                R = 0
                C = 0
                for v, t in node[1]:
                    assert type(t) == int and t > 0
                    co, rhs, need = rows[v]
                    assert need == None or any((A <= need for A in active))
                    R += t * rhs
                    C += co * t
                assert sum(C * np.where(C < 0, u, l)) > R
        assert all((type(x) is int for x in l)) and all((x is None or type(x) is int for x in up))
        walk(tree, np.array(l, dtype=object), np.array(up, dtype=object), [])
        cnt['rows'] += len(rows)
        cnt['matrices'] += 1
        print(filename, 'pass', cnt, flush=True)
# Exhaust all greedy residual sizes and both sets of trace symmetry classes.
assert cases == {(10, None, None, ()), (12, None, None, ())} | {(13, h, None, ()) for h in reps - {255}} | {(13, 255, None, p) for p in [(13, 0), (13, 1, 0), (13, 2, 0), (13, 3, 0), (13, 4), (13, 5)]} | {(13, 255, h, (13, 3, 1, 0)) for h in reps}
assert cnt == collections.Counter({'outer': 3, 'rows': 3832, 'matrices': 38, 'L': 2123, 'R': 2042, 'I': 43})
print('PASS', cnt)
