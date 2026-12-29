"""Exact enumeration for six unpaired nonempty rows, Python 3.10+."""
from functools import cache
from itertools import combinations


@cache
def orders(n):
    """Natural labels. Each mask lists the principal ideal including its top."""
    if not n:
        return [()]
    return [p + (m | 1 << (n-1),) for p in orders(n-1)
            for m in range(1 << (n-1)) if ideal(p, m)]


def ideal(p, mask):
    return all(not (mask >> i & 1) or not row & ~mask for i, row in enumerate(p))


@cache
def upsets(p):
    return [m for m in range(1 << len(p)) if ideal(p, ~m)]


@cache
def lower(p):
    joins = []
    for i, j in combinations(range(len(p)), 2):
        pair = (1 << i) | (1 << j)
        upper = [k for k, r in enumerate(p) if r & pair == pair]
        if upper:
            first = 1 << upper[0]
            if any(not (p[k] & first) for k in upper):
                return (), (), 0
            joins.append((pair, first))

    def closed(mask):
        return all(mask & pair != pair or mask & output for pair, output in joins)

    irreducible = (1 << len(p))-1
    for pair, output in joins:
        if not pair & output:
            irreducible &= ~output
    return ([m for m in range(1 << len(p)) if closed(m)],
            [m for m in upsets(p) if closed(~m)], irreducible)


@cache
def min_cover(masks, full):
    """Each recursion covers one specified selection. Masks include singletons."""
    @cache
    def visit(todo):
        if not todo:
            return 0
        if todo.bit_count() <= 6 and any(todo & m == todo for m in masks):
            return 1
        return 1 + min(visit(todo & ~m) for m in masks if m & (todo & -todo))
    answer = visit(full)
    visit.cache_clear()
    return answer


def solve(p, q, parity):
    choices, columns, irr = lower(p)
    if not choices:
        return
    a = len(p)
    tests = [x | (y << a) for x in choices for y in upsets(q)
             if (x.bit_count()+y.bit_count()) % 2 == parity]
    full = (1 << len(tests))-1
    tight = []
    singles = 0
    for x in columns:
        for y in upsets(q):
            r = x | (y << a)
            if r.bit_count() % 2 == parity:
                singles |= 1 << tests.index(r) if r in tests else 0
            else:
                mask = sum(1 << i for i, c in enumerate(tests) if (r ^ c).bit_count() == 1)
                tight.append((r, mask))
    covered = singles
    for _, mask in tight:
        covered |= mask
    if covered != full:
        return
    masks = {m for _, m in tight if m}
    # A singleton contained in a larger mask never improves the unrestricted cover.
    for i in range(len(tests)):
        if singles >> i & 1 and not any(m >> i & 1 for m in masks):
            masks.add(1 << i)
    total = min_cover(tuple(sorted(masks)), full)
    best = 100
    # Repeated or ineffective tight patterns need be used only once or not at all.
    for k in range(1 + (2 if a == 3 else 3)):
        for chosen in combinations(tight, k):
            used, left = 0, full
            for r, mask in chosen:
                if used & r & irr:
                    break
                used |= r
                left &= ~mask
            else:
                if left & ~singles:
                    continue
                best = min(best, left.bit_count())
                # Every uncovered test needs a different slack-one point.
                signatures = {sum(1 << i for i, c in enumerate(tests)
                                  if left >> i & 1 and c >> j & 1) for j in range(a)}
                if len(signatures) != a:
                    raise ValueError("unseparated lower rows")
    return total, best


for size in range(3, 7):
    for t in range(2):
        summaries = [r for p in orders(size) for q in orders(6-size)
                     if (r := solve(p, q, t))]
        print(size, t, len(orders(size))*len(orders(6-size)), len(summaries),
              min(i for i, j in summaries), sum(j < 100 for i, j in summaries),
              min(j for i, j in summaries))
