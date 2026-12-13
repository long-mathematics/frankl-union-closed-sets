"""Exact certification for two intersecting four-sets."""

from collections import Counter, deque
from fractions import Fraction as F
from itertools import combinations


def check(test):
    if not test:
        raise ArithmeticError("certificate failed")


def matching(sources, cost, force, fixed):
    # Each matched unit of negative cost can be charged to a unit of
    # positive cost forced by choosing that row. Returns a feasible flow.
    s, t = -1, -2
    net = {s: {}, t: {}}
    def add(i, j, val):
        net.setdefault(i, {})[j] = val
        net.setdefault(j, {})[i] = 0
    for i in sources:
        add(s, i, -cost[i])
        for j in force[i]-fixed:
            if cost[j] > 0:
                if j not in net:
                    add(j, t, cost[j])
                add(i, j, -cost[i])
    ret = 0
    while True:
        parent = {s: None}
        queue = deque([s])
        while queue and t not in parent:
            i = queue.popleft()
            for j, cap in net[i].items():
                if cap > 0 and j not in parent:
                    parent[j] = i
                    queue.append(j)
        if t not in parent:
            return ret, set(parent)
        path = []
        j = t
        while j != s:
            i = parent[j]
            path.append((i, j))
            j = i
        delta = min(net[i][j] for i, j in path)
        for i, j in path:
            net[i][j] -= delta
            net[j][i] += delta
        ret += delta


def extremizers(c, a, b, h):
    n = 8-c
    top, core = (1 << n)-1, (1 << c)-1
    e, f = 15, (top ^ 15) | core
    check((e | f) == top and (e & f) == core and f.bit_count() == 4)
    cost = [a*(x & core).bit_count()+b*(x >> c).bit_count()-h
            for x in range(top+1)]
    check(0 not in cost)
    neg = {i for i, w in enumerate(cost) if w < 0}
    answers = []
    tally = Counter()
    def visit(fixed, absent):
        tally['nodes'] += 1
        consequences = fixed | {0, e, f, top}
        force = {i: {i | j for j in consequences} for i in neg-fixed-absent}
        sources = sorted(i for i in force if force[i].isdisjoint(absent))
        base = sum(cost[i] for i in fixed)
        if not sources:
            check(base >= 0)
            if base == 0:
                check(all((i | j) in fixed for i in fixed for j in consequences))
                answers.append(frozenset(fixed))
            return
        bound = base + sum(cost[i] for i in sources)
        if bound <= 0:
            cover, exposed = matching(sources, cost, force, fixed)
            bound += cover
        if bound > 0:
            tally['pruned'] += 1
            return
        # The order affects the runtime only.
        chosen = max(sources, key=lambda x: (
            x in exposed, sum((x | y) not in exposed and (x | y) not in fixed
                               for y in sources if y in exposed), -cost[x]))
        visit(fixed | force[chosen], absent)
        visit(fixed, absent | {chosen})
    visit({top}, set())
    return n, answers, tally


def verify(c, a, b, h, count):
    n, ans, tally = extremizers(c, a, b, h)
    p = F(h, a*c+b*(n-c))
    check(len(set(ans)) == len(ans) == count)
    check(all(0 in f for f in ans))
    profile = {f: tuple(F(sum(x >> i & 1 for x in f), len(f))
                        for i in range(n)) for f in ans}
    strong = min(max(min(profile[g][i] for g in ans if g <= f)
                     for i in range(n)) for f in ans)
    check(strong > p)
    avgs = sorted({(sum(v[:c])/c, sum(v[c:])/(n-c)) for v in profile.values()})
    check(avgs[0][0] < p < avgs[-1][0])
    for x, y in avgs:
        check(c*a*x+(n-c)*b*y == h)
    print("overlap", c, "threshold", p, "equalities", len(ans),
          "common frequency at least", strong)
    print("  profiles", " ".join(f"({x},{y})" for x, y in avgs))
    print("  nodes", tally['nodes'], "positive lower bounds", tally['pruned'])


if __name__ == '__main__':
    verify(3, 11, 11, 25, 10)
    verify(2, 99, 68, 214, 9)
    verify(1, 35, 18, 63, 36)
