"""Solve the one-law rate test exactly, or check a rational upper certificate.

Input is JSON. Rows are decimal bit masks and weights are positive counts.
See rate-search.md for the format, proof and examples. Python 3.10+.
"""
from collections import Counter, defaultdict, deque
from fractions import Fraction as Q
from functools import lru_cache
from math import lcm, prod
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")


def parse(data):
    n, rows = data["n"], data["counts"]
    assert type(n) is int and n > 0
    assert all(type(x) is int and 0 <= x < 1 << n and type(c) is int and c > 0
               for x, c in rows)
    C = dict(rows)
    assert len(C) == len(rows) and C
    assert all((x | y) in C and C[x | y] >= C[x] for x in C for y in C)
    total = sum(C.values())
    p = [Q(sum(c for x, c in C.items() if x >> i & 1), total) for i in range(n)]
    return n, C, p


def projection(C, S):
    P = Counter()
    for x, c in C.items():
        P[x & S] += c
    return P


def capacity_factor(P, V):
    # exp(total * cross entropy). V is allowed to be unnormalized.
    assert set(V) == set(P) and all(c > 0 for c in V.values())
    assert all(V[x] <= V[y] for x in V for y in V if x | y == y)
    return prod((Q(sum(V.values()))/V[x])**c for x, c in P.items())


def check(data):
    # Standalone verification. Does not call the simplex or capacity solver.
    n, C, p = parse(data)
    offset = Q(data["offset"])
    tests = data["tests"]
    loads = [offset]*n
    M = capacity_factor(C, C)
    terms = [(M, offset-Q(1, 2))]
    for spec in tests:
        S = spec["mask"]
        price = Q(spec["price"])
        assert type(S) is int and 0 < S < (1 << n)-1 and price > 0
        assert all(type(x) is int and type(c) is int and c > 0
                   for x, c in spec["counts"])
        V = dict(spec["counts"])
        assert len(V) == len(spec["counts"])
        terms.append((capacity_factor(projection(C, S), V), price))
        for i in range(n):
            if S >> i & 1:
                loads[i] += price
    assert all(a >= b for a, b in zip(loads, p))
    D = lcm(*(w.denominator for _, w in terms))
    result = prod(r**int(D*w) for r, w in terms)
    return (result > 1)-(result < 1)


def split(P):
    # Maximum total excess over the mean among upper sets, by minimum cut.
    src, sink = -1, -2
    cap = defaultdict(Counter)
    n, m = len(P), sum(P.values())

    def arc(u, v, c):
        cap[u][v] += c
        cap[v][u] += 0

    for i in P:
        a = n*P[i]-m
        if a > 0:
            arc(src, i, a)
        if a < 0:
            arc(i, sink, -a)
        for j in P:
            if i != j and i | j == j:
                arc(i, j, n*m+1)
    while True:
        prev, todo = {src: None}, deque([src])
        while todo and sink not in prev:
            u = todo.popleft()
            for v, flow in cap[u].items():
                if flow > 0 and v not in prev:
                    prev[v] = u
                    todo.append(v)
        if sink not in prev:
            return P.keys() & prev.keys()
        v, path = sink, []
        while v != src:
            path.append((prev[v], v))
            v = prev[v]
        step = min(cap[i][j] for i, j in path)
        for i, j in path:
            cap[i][j] -= step
            cap[j][i] += step


@lru_cache(maxsize=8192)
def fitted(entries):
    P = dict(entries)
    if all(P[x] <= P[y] for x in P for y in P if x | y == y):
        return tuple((x, Q(v)) for x, v in entries)
    H = split(P)
    if not H:
        return tuple((x, Q(sum(P.values()), len(P))) for x in P)
    assert len(H) < len(P)
    result = fitted(tuple((x, c) for x, c in entries if x in H))
    result += fitted(tuple((x, c) for x, c in entries if x not in H))
    V = dict(result)
    assert all(V[x] <= V[y] for x in P for y in P if x | y == y)
    return result


class Log:
    """An exact logarithm log(value) / den, used after scaling by total."""
    def __init__(self, value=Q(1), den=1):
        self.value = Q(value)
        self.den = den

    def __mul__(self, w):
        c = w if isinstance(w, Q) else Q(w)
        if not w or self.value == 1:
            return Log()
        p = c/self.den
        return Log(self.value**p.numerator, p.denominator)

    def __add__(self, other):
        if other.value == 1:
            return self
        if self.value == 1:
            return other
        d = lcm(self.den, other.den)
        return Log(self.value**(d//self.den)*other.value**(d//other.den), d)

    def __lt__(self, other):
        return self.value**other.den < other.value**self.den

    def __eq__(self, other):
        return self.value**other.den == other.value**self.den


def solve(data):
    n, C, p = parse(data)
    all_bits = (1 << n)-1
    # Maximize (total, frequency score) in lexicographic order.
    # Variable 0,...,n-1 represents a weight, n+S represents a slack.
    nonbasic = list(range(n))
    cost = [(Q(1), t) for t in p]
    basic, a, rhs = [], [], []
    for S in range(1, all_bits+1):
        P = projection(C, S)
        V = dict(fitted(tuple(sorted(P.items()))))
        basic.append(n+S)
        a.append([Q(S >> i & 1) for i in range(n)])
        rhs.append(Log(capacity_factor(P, V)))
    total = rhs[-1]
    while True:
        # Bland's rule on both choices.
        enter = [j for j, pair in enumerate(cost) if pair > (0, 0)]
        if not enter:
            break
        j = min(enter, key=nonbasic.__getitem__)
        r = min((k for k, row in enumerate(a) if row[j] > 0),
                key=lambda k: (rhs[k]*(1/a[k][j]), basic[k]))
        pivot = a[r][j]
        basic[r], nonbasic[j] = nonbasic[j], basic[r]
        rhs[r] = rhs[r]*(1/pivot)
        a[r][j] = Q(1)
        a[r] = [h/pivot for h in a[r]]
        for k, row in enumerate(a):
            if k != r and row[j]:
                multiplier = row[j]
                rhs[k] = rhs[k]+rhs[r]*(-multiplier)
                row[j] = Q(0)
                a[k] = [h-multiplier*v for h, v in zip(row, a[r])]
        mult = cost[j]
        cost[j] = (Q(0), Q(0))
        cost = [(u-h*mult[0], v-h*mult[1]) for (u, v), h in zip(cost, a[r])]

    # Check primal feasibility and the achieved score separately.
    w = [Log() for _ in p]
    for k, var in enumerate(basic):
        if var < n:
            w[var] = rhs[k]
    assert all(v.value >= 1 for v in w) and sum(w, Log()) == total
    for S in range(1, all_bits+1):
        P = projection(C, S)
        V = dict(fitted(tuple(sorted(P.items()))))
        bound = Log(capacity_factor(P, V))
        assert not bound < sum((w[i] for i in range(n) if S >> i & 1), Log())
    score = sum((v*t for v, t in zip(w, p)), Log())

    # Remove the first objective using its equality w(V)=H.
    shift = min(v/u for u, v in cost if u < 0)
    z, tests = shift, []
    dual = total*shift
    for var, (u, v) in zip(nonbasic, cost):
        price = shift*u-v
        assert price >= 0
        if var < n or not price:
            continue
        S = var-n
        if S == all_bits:
            z += price
            dual = dual+total*price
            continue
        P = projection(C, S)
        V = dict(fitted(tuple(sorted(P.items()))))
        scale = lcm(*(t.denominator for t in V.values()))
        dual = dual+Log(capacity_factor(P, V))*price
        tests.append(dict(mask=S, price=str(price),
                          counts=sorted((x, int(t*scale)) for x, t in V.items())))
    assert len(tests) < n and score == dual
    result = dict(n=n, counts=sorted(C.items()), offset=str(z), tests=tests)
    sign = check(result)
    half = total*Q(1, 2)
    assert sign == int(half < score)-int(score < half)
    return result, sign


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("check", "solve"):
        raise SystemExit("usage: python3 -IB rate_search.py {check,solve} input.json")
    with open(sys.argv[2], encoding="utf-8") as f:
        data = json.load(f)
    if sys.argv[1] == "check":
        s = check(data)
        print({-1: "strict violation", 0: "upper bound at half", 1: "inconclusive upper bound"}[s])
    else:
        result, s = solve(data)
        print(json.dumps(result, indent=2))
        print({-1: "strict violation", 0: "optimum at half", 1: "optimum above half"}[s],
              file=sys.stderr)
