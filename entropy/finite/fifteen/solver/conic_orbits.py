"""Rank and marked-incidence rows for normalized families with a fixed star order."""
from collections import Counter, defaultdict
from itertools import groupby


def marked_counts(parts):
    if sum(parts) != 15 or not parts or min(parts) < 1 or max(parts) > 12:
        raise ValueError("invalid star partition of 15")
    counts = {k: 0 for k in range(3, 16)}
    counts[15] = 1
    for s in parts:
        counts[15 - s] += 1
        counts[14] += s - 1
    return counts


def components(parts):
    result = []
    offset = 0
    for size, group in groupby(parts):
        copies = len(tuple(group))
        result.append((size, copies, offset))
        offset += size * copies
    return result


def orbit_rows(parts, rank, union_sizes, minimum=4, *, members=None, populations=None):
    n = sum(parts)
    if not parts or not 15 <= n <= 21 or min(parts) < 1 or max(parts) > n-3 or tuple(sorted(parts, reverse=True)) != tuple(parts):
        raise ValueError("expected a decreasing normalized star partition on 15 through 21 points")
    blocks = components(parts)
    top = (1 << n) - 1
    marks = {top}
    for size, copies, offset in blocks:
        for j in range(copies):
            start = offset + j * size
            marks.add(top ^ (((1 << size) - 1) << start))
            marks.update(top ^ (1 << i) for i in range(start + 1, start + size))

    def representative(mask):
        canonical = 0
        for size, copies, offset in blocks:
            states = []
            for j in range(copies):
                block = (mask >> (offset + j * size)) & ((1 << size) - 1)
                if block and not block & 1:
                    return None
                states.append(block.bit_count())
            for j, state in enumerate(sorted(states)):
                canonical |= ((1 << state) - 1) << (offset + j * size)
        return canonical

    if populations is None:
        sizes = Counter(representative(mask) for mask in range(top + 1))
        sizes.pop(None, None)
    else:
        sizes = dict(populations)
    residuals = {s: w for s, w in sizes.items() if minimum <= s.bit_count() <= n-2 and s not in marks}
    rank_counts = defaultdict(list)
    joint_counts = defaultdict(list)
    arcs = set()
    for s, w in residuals.items():
        key = ("orbit", s)
        yield ("orbit-cap", s), ([(key, 1)], w)
        a = s.bit_count()
        rank_counts[a].append((key, -1))
        counts = Counter((b.bit_count(), (s | b).bit_count()) for b in marks)
        for (b, u), count in counts.items():
            joint_counts[a, b, u].append((key, -count))
        for mark in marks:
            target = representative(s | mark)
            if target not in marks and target != s:
                arcs.add((s, target))
    if members is not None:
        k = (members-1)//2 - n
        for size, copies, offset in blocks:
            centers = sum(1 << (offset+j*size) for j in range(copies))
            leaves = centers * ((1 << size)-2)
            for axes, cap in ((centers, k), (leaves, k-4)):
                if axes:
                    terms = [(("orbit", s), (s & axes).bit_count()) for s in residuals]
                    yield ("degrees", axes), (terms, axes.bit_count()*cap)
            for j in range(copies):
                center = offset+j*size
                for s in residuals:
                    if s & (1 << center):
                        for leaf in range(center+1, center+size):
                            if not s & (1 << leaf):
                                target = representative(s | (1 << leaf))
                                if target not in marks:
                                    arcs.add((s, target))
    for s, t in sorted(arcs):
        terms = [(("orbit", s), sizes[t])]
        if t in residuals:
            terms.append((("orbit", t), -sizes[s]))
        yield ("mark-union", s, t), (terms, 0)
    for a in range(3, n-1):
        terms = [(rank.F(a), 1), *rank_counts[a]]
        for sign in (1, -1):
            yield ("orbit-rank", a, sign), ([(key, sign * c) for key, c in terms], 0)
        for b in range(3, n+1):
            for u in union_sizes(n, a, b):
                terms = [(rank.W(a, b, u), 1), *joint_counts[a, b, u]]
                for sign in (1, -1):
                    yield ("orbit-pairs", a, b, u, sign), ([(key, sign * c) for key, c in terms], 0)
