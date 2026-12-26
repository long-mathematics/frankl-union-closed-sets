"""Local checks, Python 3.10+. No numerical integration is used."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise SystemExit("Enable assertions")


def closed(rows):
    return all(x | y in rows for x in rows for y in rows)


def columns(rows, n):
    return {frozenset(x for x in rows if x >> i & 1) for i in range(n)} - {frozenset()}


families = events = padded = deleted = 0
for mask in range(1, 256):
    rows = {x for x in range(8) if mask >> x & 1}
    if not closed(rows):
        continue
    families += 1
    for factors in product([F(1), F(1, 2), F(2, 3)], repeat=3):
        total = prior = 0
        for x in rows:
            weight = F(1)
            for i, u in enumerate(factors):
                if x >> i & 1:
                    weight *= u
            prior += weight
        for marks in range(8):
            conditional = {}
            for x in rows:
                if marks & x:
                    continue
                joint = F(1)
                for i, u in enumerate(factors):
                    bit = 1 << i
                    if x & bit:
                        joint *= u
                    else:
                        joint *= 1-u if marks & bit else u
                if joint:
                    conditional[x] = joint
                    total += joint
            if conditional:
                events += 1
                assert closed(conditional)
                assert len(set(conditional.values())) == 1
        assert total == prior

    cols = columns(rows, 3)
    if len(cols) != 3 or max(map(len, cols)) == len(rows):
        continue
    degree = max(map(len, cols))
    shell = {7} | {max(rows - col) for col in cols}
    assert len(shell) == 4 and shell <= rows
    assert degree == 3 + max(len(col - shell) for col in cols)
    deleted += 1
    for k in range(2, 7):
        top = (1 << (3 + k)) - 1
        extended = rows | {top} | {top ^ (1 << i) for i in range(3, 3+k)}
        new = columns(extended, 3+k)
        assert closed(extended) and len(extended) == len(rows)+k+1
        assert len(new) == 3+k and max(map(len, new)) == degree+k+1
        padded += 1


def ratio(d):
    return 1 + 1/(1-2*d)


assert ratio(F(".425")) == F(23, 3)
assert ratio(F(319461404097, 790335037970)) > ratio(F(".40421009919")) > F("6.21975694")
print("Three-point supports", families, "positive conditional laws", events)
print("Separated deletions", deleted, "padding examples", padded)
print("Rational ratio comparisons passed")
