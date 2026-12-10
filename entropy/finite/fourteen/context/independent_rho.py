"""Check that any 12 distinct nonempty union-closed sets have max frequency >=8.
Compress equal columns and order points by frequency. Within a separating family
the maximal member missing i contains every j>i in this order. Thus point d
is contained in d distinct sets (the d-1 maxima and the top). It suffices to
consider 4<=d<=7. List every possible choice of the d-1 maxima; they constrain
every other set by implications. Search in descending integer order, so a union
of incomparable sets must already have been chosen. Mandatory sets cannot be
skipped. The same test applies at each smaller threshold.
For 13 sets, remove an inclusion-minimal nonempty set and apply the 12-set case.
This computation uses no previously published small-size results.
"""
import itertools, collections
if not __debug__:
    raise RuntimeError('Run this checker without -O.')

def test(d, n, r):
    top = (1 << d) - 1
    pts = [1 << i for i in range(d)]
    count = collections.Counter()

    def visit(have, left, need, freq):
        count['nodes'] += 1
        if len(have) == n:
            assert need or max(freq) >= r, (n, r, d, have)
            return
        room = n - len(have)
        if len(need) > room or len(left) < room:
            return
        if any((freq[i] + sum((bool(b & j) for j in need)) >= r for i, b in enumerate(pts))):
            return
        for i, x in enumerate(left):
            if len(left) - i < room:
                break
            if all(((x | y) in have for y in have)):
                visit(have | {x}, left[i + 1:], need - {x}, [f + bool(b & x) for f, b in zip(freq, pts)])
            if x in need:
                break
    for q in itertools.product(*(range(top + 1 - 2 * b, top + 1 - b) for b in pts[:-1])):
        count['tuples'] += 1
        need = set(q)

        def ok(x):
            return all(((b & x) or (x | w) == w for b, w in zip(pts, q)))
        if not all(map(ok, q)):
            continue
        count['compatible'] += 1
        visit({top}, [x for x in range(top - 1, 0, -1) if ok(x)], need, [1] * d)
    print(n, r, d, count, flush=True)
    return count['nodes']
for n, r in [(1, 1), (2, 2), (3, 2), (4, 3), (5, 4), (12, 8)]:
    count = sum((test(d, n, r) for d in range(n.bit_length(), r)))
    print('PASS', n, r, count)
