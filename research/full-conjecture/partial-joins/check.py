"""Exact partial-join checks and floating-point tests of the entropy estimates."""

from itertools import combinations, permutations, product
from math import comb, log2, sqrt
from fractions import Fraction
from collections import Counter
from random import Random


def small(n, d):
    return sum(comb(n, i) for i in range(d + 1))


def points(mask):
    while mask:
        x = mask & -mask
        yield x
        mask ^= x


def masks(n, d):
    for j in range(d + 1):
        for indices in combinations(range(n), j):
            yield sum(1 << i for i in indices)


def data(r, g, l):
    assert g % (r - 1) == 0 and 1 <= l < r - 1
    h = g // (r - 1)
    blocks = [((1 << g) - 1) << (g * j) for j in range(r)]
    windows = {}
    for j in range(r):
        order = [i for i in range(r) if i != j]
        for k, i in enumerate(order):
            windows[i, j] = sum(((1 << h) - 1) << (g*j + h*((k+t) % (r-1)))
                                for t in range(l))
    fixed = [sum(windows[i, j] for j in range(r) if i != j) for i in range(r)]
    assert all(sum(bool(x & f) for f in fixed) == l for x in points((1 << (r*g))-1))
    return blocks, windows, fixed


def counts(r, g, l, d):
    # Inclusion-exclusion for active subsets of the first block.
    _, windows, _ = data(r, g, l)
    active = 0
    for k in range(r):
        for selected in combinations(range(1, r), k):
            covered = 0
            for i in selected:
                covered |= windows[i, 0]
            left = g - covered.bit_count()
            active += (-1)**k * (2**left - small(left, d))
    m = small(r*g, d) + r*(2**g - small(g, d)) + 1
    degree = (small(r*g - 1, d) + 2**(g-1) - small(g-1, d)
              + (r-1)*(2**g - small(g, d) - active) + l*active)
    return m, active, degree


def example(r, g, l, d):
    blocks, windows, fixed = data(r, g, l)
    n = r*g
    whole = (1 << n) - 1
    star = next(s for s in masks(n, d+1)
                if s.bit_count() == d+1 and all(s & t for t in fixed)
                and all(s & ~b for b in blocks))
    family = {s: whole ^ s for s in masks(n, d)}
    family[star] = 0
    active = []
    for i, block in enumerate(blocks):
        for word in range(1 << g):
            if word.bit_count() <= d:
                continue
            s = word << (i*g)
            if all(s & windows[j, i] for j in range(r) if j != i):
                active.append(s)
                family[s] = (block ^ s) | fixed[i]
            else:
                family[s] = whole ^ s
    m, size, degree = counts(r, g, l, d)
    assert len(family) == m == len(set(family.values()))
    assert len(active) == r*size
    for s in family:
        assert all(s ^ i in family for i in points(s))
    rows = list(family.values())
    assert all(sum(bool(t & i) for t in rows) == degree for i in points(whole))

    # Column masks of all the principal ideals and of each point omission.
    basis = {}
    for s, x in family.items():
        target = sum(1 << i for i, y in enumerate(rows) if not y & ~x)
        omission = sum(1 << i for i, y in enumerate(rows) if not y & s)
        assert target == omission
        basis[s] = target
    columns = set(basis.values())
    assert len(columns) == m
    family_rows = set(rows)
    missing = set()
    for x in rows:
        for y in rows:
            if x | y not in family_rows:
                missing.add(x | y)
    bad = {s for s, x in family.items() if any(not u & ~x for u in missing)}
    assert bad.isdisjoint(active)
    generator_errors = sum((x & basis[i]) not in columns
                           for x in columns for i in points(whole))
    assert bool(generator_errors) == bool(bad)
    failures = sum((x & y) not in columns for x in columns for y in columns)
    assert failures <= len(bad)**2
    assert all((basis[s] & y) in columns for s in family if s not in bad
               for y in columns)
    print((r, g, l, d), m, degree, len(active), len(bad), generator_errors, failures)
    return family



def entropy(counts):
    total = sum(counts)
    return sum(q*log2(total/q) for q in counts if q) / total


def f(a, b):
    return (a+b)*entropy((a, b)) if a+b else 0


PHI = (1+sqrt(5))/2


def tables():
    count = 0
    for a, b, c, d in product(range(13), repeat=4):
        info = f(a+c, b+d) - f(a, b) - f(c, d)
        assert info >= -1e-10
        left = f(a, b+c+d)
        assert left + 1e-10 >= PHI/2*(f(a, b)+f(a, c)) - sqrt(8*max(0, info)*f(a, b))
        count += 1
    print("Scalar tests on integer tables", count)


def joint_test(law, bits):
    total = sum(law.values())

    def H(func):
        counts = Counter()
        for (x, y), q in law.items():
            counts[func(x, y)] += q
        return entropy(counts.values())

    hx = H(lambda x, y: x)
    hy = H(lambda x, y: y)
    hz = H(lambda x, y: x | y)
    hzx = H(lambda x, y: (x | y, x)) - hx
    hzy = H(lambda x, y: (x | y, y)) - hy
    j = max(0, hx + hy - entropy(law.values()))
    for order in permutations(bits):
        past = 0
        t = 0
        for bit in order:
            before, after = Counter(), Counter()
            now = past | bit
            for (x, y), q in law.items():
                before[x & past] += q
                after[x & now] += q
            for (x, y), q in law.items():
                if not y & bit:
                    t += q * log2(before[x & past] / after[x & now]) / total
            past = now
        assert hzy + 1e-10 >= t-j
        assert hz + 1e-10 >= PHI/2*(hzx+t-j) - sqrt(8*t*j)


def information_tests():
    rand = Random(264097)
    bits = [1, 2, 4]
    count = 0
    for _ in range(100):
        a = {i: rand.randint(1, 20) for i in rand.sample(range(8), rand.randint(2, 8))}
        b = {i: rand.randint(1, 20) for i in rand.sample(range(8), rand.randint(2, 8))}
        pairs = list(product(a, b))
        independent = {(x, y): a[x]*b[y] for x, y in pairs}
        dependent = {p: rand.randint(1, 30) for p in rand.sample(pairs, len(pairs)//2)}
        close = {p: 10000*q+rand.randint(0, 9) for p, q in independent.items()}
        success = {(x, y): q for (x, y), q in independent.items() if x | y in a}
        for law in (independent, dependent, close, success):
            if law:
                joint_test(law, bits)
                count += 6
    print("Joint law and order tests", count)


def prefixes(family):
    # In each cell given two partners and their success bits, check every
    # prefix exactly. The products give the count forms of entropy.
    whole = max(family.values())
    rows = set(family.values())
    count = 0
    for y, z in product(sorted(rows)[:9], repeat=2):
        cells = {}
        for r, x in family.items():
            outcome = (x | y in rows, x | z in rows)
            cells.setdefault(outcome, []).append((r, x))
        for (c, d), cell in cells.items():
            order = sorted(points(whole), key=lambda i: -c*bool(y & i)-d*bool(z & i))
            a = 0
            for bit in order:
                a |= bit
                assert len({(r & a, x & ~a) for r, x in cell}) == len(cell)
                mult = 1
                for proj in ([r & a for r, x in cell], [x & ~a for r, x in cell]):
                    for v in Counter(proj).values():
                        mult *= v**v
                assert mult <= len(cell)**len(cell)
                count += 1
    print("Conditioned prefix checks", count)


if __name__ == "__main__":
    print("(blocks, block size, window, cutoff) rows degree active bad point-errors pair-errors")
    for args in [(3, 4, 1, 2), (3, 6, 1, 2), (5, 4, 2, 2), (3, 8, 1, 2)]:
        family = example(*args)
        if args[1] == 4 and args[0] == 3:
            prefixes(family)
    print("Large examples by inclusion-exclusion")
    for args, cap, exponent in [((5, 80, 1, 4), Fraction(1, 3), Fraction(1, 5)),
                                ((8, 210, 1, 7), Fraction(1, 5), Fraction(1, 8)),
                                ((9, 160, 2, 8), Fraction(3, 10), Fraction(1, 5))]:
        m, size, degree = counts(*args)
        bound = m - args[0]*size
        assert degree < m * cap
        assert bound**exponent.denominator < m**(exponent.denominator - exponent.numerator)
        print(args, "m =", m, "p <", cap, "b < m^", 1-exponent)
    tables()
    information_tests()
