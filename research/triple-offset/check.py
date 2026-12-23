"""Exact finite offsets for the seven triple paths. Python 3.10+, standard library."""
from collections import Counter, deque
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

DATA = Path(__file__).resolve().parents[1] / "triple-systems" / "anc" / "sharp"


def pay(debt, credit, forced):
    # Construct an integral transfer, then check it independently of optimality.
    graph = {x: Counter() for x in [-1, -2, *debt, *credit]}

    def edge(x, y, cap):
        graph[x][y] = cap
        graph[y][x] = 0

    for x, amount in debt.items():
        edge(-1, x, amount)
        for y in sorted(forced[x] & credit.keys()):
            edge(x, y, amount)
    for y, amount in credit.items():
        edge(y, -2, amount)

    while True:
        prev = {-1: None}
        q = deque([-1])
        while q and -2 not in prev:
            x = q.popleft()
            for y, cap in graph[x].items():
                if cap and y not in prev:
                    prev[y] = x
                    q.append(y)
        if -2 not in prev:
            break
        path = []
        y = -2
        while y != -1:
            x = prev[y]
            path.append((x, y))
            y = x
        move = min(graph[x][y] for x, y in path)
        for x, y in path:
            graph[x][y] -= move
            graph[y][x] += move

    paid, used = Counter(), Counter()
    for y in credit:
        for x, value in graph[y].items():
            if x != -2 and value:
                assert x in debt and y in forced[x] and type(value) is int and value > 0
                paid[x] += value
                used[y] += value
    assert all(used[y] <= value for y, value in credit.items())
    assert all(paid[x] <= value for x, value in debt.items())
    return sum(debt.values()) - sum(paid.values())


def verify(path):
    data = json.loads(path.read_text())
    w, t, triples = (data[k] for k in ('weights', 'threshold', 'triples'))
    W = sum(w)
    assert W > 2*t > 0 and all(a.bit_count() == 3 for a in triples)
    G = {0}
    for a in triples:
        G |= {a | x for x in G}
    assert max(G) == (1 << len(w))-1
    K = {x for x in range(1 << len(w)) if x.bit_count() >= 4} - G
    forced = {x: {x | g for g in G} - G for x in K}
    s = {x: sum(a for i, a in enumerate(w) if x >> i & 1) - t for x in G | K}

    def lower(extra):
        assert extra <= K
        R = K - extra
        loss = pay({x: -s[x] for x in R if s[x] < 0},
                   {x: s[x] for x in R if s[x] > 0}, forced)
        return sum(s[x] for x in G | extra) - loss

    def score(extra):
        H = G | extra
        assert extra <= K and all(x | y in H for x in H for y in H)
        return sum(s[x] for x in H)

    def size(c, parity):
        n = ((2-parity)*W + 2*c + W-2*t-1)//(W-2*t)
        return n + (n-parity) % 2

    special = {228} if path.stem == 'D4' else set()
    C = lower(set())
    assert C == score(special)
    print(path.stem, 'W', W, 't', t, 'base', score(set()), 'C', C,
          'odd', size(C, 1), 'even', size(C, 0))
    if K - special:
        values = {x: lower(forced[x]) for x in K - special}
        best = min(values.values())
        print(' extra row, at least', best, 'odd', size(best, 1),
              'even', size(best, 0), 'candidates checked', len(values))
        assert best > score(set())
        assert any(score(forced[x] | special) == best for x in values if values[x] == best)
        for x in values:
            if values[x] == best:
                print('  minimum mask', x)
    return C


if __name__ == '__main__':
    for name in ('P1', 'P2', 'D2', 'P3', 'D3', 'P4', 'D4'):
        verify(DATA / (name + '.json'))
