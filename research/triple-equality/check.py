"""Equality tests for the 17 positive triple certificates. Python 3.10+."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

BASE = Path(__file__).resolve().parent.parent / 'triple-systems' / 'anc' / 'certificates'


def equations(data):
    """Check each nonnegative row and the full weighted identity before use."""
    triples = data['triples']
    weights = data['weights']
    scale = data['denominator']
    maps = data['permutations']
    n = len(weights)
    N = 1 << n
    assert all(type(w) is int and w > 0 for w in weights)
    assert type(scale) is int and scale > 0 and maps
    assert all(0 < t < N and t.bit_count() == 3 for t in triples)
    assert all(any(t >> i & 1 for t in triples) for i in range(n))
    total = [0]*N
    tests = []
    for perm in maps:
        assert sorted(perm) == list(range(n))
        image = [sum(1 << perm[i] for i in range(n) if a >> i & 1)
                 for a in range(N)]
        for mult, z, b, xs in data['rows']:
            assert type(mult) is int and mult > 0
            assert len(set(xs)) == len(xs) > 0
            assert all(0 <= a < N for a in (z, b, *xs))
            top, joint = image[z], image[b]
            lower = [image[x] for x in xs]
            for x in lower:
                y = x
                for t in triples:
                    if t | top == top:
                        y |= t
                assert y == top
            assert all(x | y == joint for x, y in combinations(lower, 2))
            c = Counter([top] + [joint]*(len(lower)-1))
            c.subtract(lower)
            row = [(a, v) for a, v in c.items() if v]
            tests.append(row)
            for a, v in row:
                total[a] += mult*v
    for a in range(N):
        score = sum(w if a >> i & 1 else -w for i, w in enumerate(weights))
        assert total[a] == scale*len(maps)*score
    return tests


def exclude(rows, triples, yes, no):
    """Require a contradiction on every branch. Return the number of nodes."""
    while True:
        if yes & no:
            return 1
        old = len(yes) + len(no)
        # A subset of all closure implications suffices.
        for a in tuple(yes):
            yes.update(a | t for t in triples)
        if yes & no:
            return 1
        for row in rows:
            need = -sum(v for a, v in row if a in yes)
            free = [(a, v) for a, v in row if a not in yes and a not in no]
            lo = sum(min(0, v) for _, v in free)
            hi = sum(max(0, v) for _, v in free)
            if not lo <= need <= hi:
                return 1
            for a, v in free:
                if hi-need < abs(v):
                    (yes if v > 0 else no).add(a)
                if need-lo < abs(v):
                    (no if v > 0 else yes).add(a)
            if yes & no:
                return 1
        if len(yes) + len(no) != old:
            continue
        for a in tuple(yes):
            yes.update(a | b for b in tuple(yes))
        if len(yes) + len(no) == old:
            break
    score = Counter()
    for row in rows:
        free = [a for a, _ in row if a not in yes and a not in no]
        for a in free:
            score[a] += Fraction(1, len(free))
    assert score, "No contradiction found"
    x = score.most_common(1)[0][0]
    left = exclude(rows, triples, yes | {x}, no.copy())
    right = exclude(rows, triples, yes.copy(), no | {x})
    return 1 + left + right


def main():
    files = sorted(BASE.glob('*.json'))
    assert len(files) == 17
    print("Pattern   Equations   No-empty nodes   Proper-subset nodes")
    totals = [0, 0, 0]
    for path in files:
        data = json.loads(path.read_text())
        rows = equations(data)
        top = (1 << len(data['weights']))-1
        triples = data['triples']
        a = exclude(rows, triples, {top}, {0})
        b = sum(exclude(rows, triples, {0, top},
                        {x for x in range(1, t) if x | t == t})
                for t in triples)
        counts = [len(rows), a, b]
        print(f"{path.stem:<9}{len(rows):>10}{a:>17}{b:>22}")
        totals = [u+v for u, v in zip(totals, counts)]
    print("Totals", *totals)


if __name__ == '__main__':
    main()
