"""Finite tests for distinct columns and the weighted lower tail, Python 3.10+."""
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import factorial, prod

if not __debug__:
    raise SystemExit("Enable assertions")

N = 256
bits = (1, 2, 4, 8)


@cache
def loss(m, a):
    # Round ln(m/a)/ln(m) DOWN for a stronger local constraint.
    return max(j for j in range(N+1) if a**N <= m**(N-j))


def cells(rows, mask):
    groups = {}
    for x in rows:
        groups.setdefault(x & mask, []).append(x)
    return groups.values()


def weights(rows, reps, used):
    free = tuple(i for i in reps if not used & i)
    constraints = []
    for cell in cells(rows, used):
        n = len(cell)
        a = N//2-loss(len(rows), n)
        if a > 0:
            constraints.append([N*sum(bool(x&i) for x in cell)-n*a for i in free])
    for den in (1,4,8,16):
        choices = []
        for indices in combinations(range(den+len(free)-1),len(free)-1):
            divs = (-1,)+indices+(den+len(free)-1,)
            w = [b-a-1 for a,b in zip(divs,divs[1:])]
            assert sum(w)==den
            if all(sum(c*v for c,v in zip(line,w)) >= 0 for line in constraints):
                choices.append(w)
        if choices:
            avg = [Q(sum(v),den*len(choices)) for v in zip(*choices)]
            return [(i,w) for i,w in zip(free,avg) if w]
    raise AssertionError((rows,used))


def test(rows):
    m = len(rows)
    # Upper rounding for the final moment comparison.
    step = Q(min(j for j in range(N+1) if 2**N <= m**j),N)
    columns = {}
    for i in bits:
        col = frozenset(x for x in rows if x&i)
        if col:
            columns.setdefault(col,i)
    reps = tuple(columns.values())
    assert len(reps) >= 3
    paths = {(): Q(1)}
    for _ in range(3):
        new = {}
        for path,prob in paths.items():
            for i,w in weights(rows,reps,sum(path)):
                assert i not in path
                new[path+(i,)] = prob*w
        paths = new
        assert sum(paths.values()) == 1
    for mask in range(1,8):
        bound = prod(min(1,Q(1,2)+j*step) for j in range(3) if mask >> j & 1)
        value = 0
        for path,prob in paths.items():
            avoid = sum(i for j,i in enumerate(path) if mask >> j & 1)
            value += prob*sum(not x&avoid for x in rows)/m
        assert value <= bound
    return len(paths)


# Exact scalar comparisons for the differential inequality and m>=8.
e_lower = sum(Q(1,factorial(i)) for i in range(8))
assert e_lower*(Q(1,2)+Q(5,7))**2 > 4
assert (e_lower+Q(9,8*factorial(8)))**2 < 8
print("Scalar checks passed")
count = paths = 0
for m in range(8,17):
    for rows in combinations(range(16),m):
        family = set(rows)
        if not all(x|y in family for x,y in combinations(rows,2)):
            continue
        paths += test(rows)
        count += 1
print(count,"union-closed families on four positions with at least eight rows")
print(paths,"positive-probability lists of three distinct positions")
print(7*count,"mixed omission moments checked")
