"""Necessary rank and pair inequalities from the exterior fibers of a fixed triple."""
from collections import Counter, defaultdict
from itertools import permutations
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from local import rank


def canonical(selected):
    return min(tuple(sorted(sum(1 << p[i] for i in range(3) if mask & (1 << i)) for mask in selected))
               for p in permutations(range(3)))


def rows(points=16):
    types = set()
    for code in range(128, 256):
        chosen = {mask for mask in range(8) if code & (1 << mask)}
        if all(a | b in chosen for a in chosen for b in chosen):
            types.add(canonical(chosen))
    same_exterior = defaultdict(Counter)
    for e in range(points - 2):
        lists = defaultdict(list)
        capacity = []
        for trace in sorted(types):
            if (e == 0 and trace != (0, 7)) or (e > 0 and any(e+t.bit_count() < 4 for t in trace)):
                continue
            key = ("triple-fiber", e, sum(1 << t for t in trace))
            capacity.append((key, 1))
            for h, freq in Counter(t.bit_count() for t in trace).items():
                lists[h].append((key, freq))
            for s in trace:
                a = e + s.bit_count()
                if not 3 <= a <= 7:
                    continue
                for t in trace:
                    b = e + t.bit_count()
                    if a <= b <= 7:
                        same_exterior[a, b, e + (s | t).bit_count()][key] += 1
        yield capacity, comb(points - 3, e)
        for h in range(4):
            a=e+h
            terms = lists[h].copy()
            rhs = int(a == 0)
            if 3 <= a <= points - 2:
                terms.append((rank.k(a,3,e+3),-1))
            if a >= 3:
                terms.append((rank.W(3,a,e+3),-1))
            yield terms, rhs
            yield [(v,-w) for v,w in terms], -rhs
    # Every input row of ranks 3..7 is residual when marked ranks are >=8.
    for (a,b,u), counts in same_exterior.items():
        yield list(counts.items()) + [(rank.k(a,b,u),-1)], 0
