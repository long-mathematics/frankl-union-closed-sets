"""Finite checks for fibres.md. Python 3.10+, standard library only."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions.")


def subsets(mask):
    sub = mask
    while True:
        yield sub
        if sub == 0:
            return
        sub = (sub-1) & mask


def heavy_and_deletion(rows, n):
    """Work with the exact quantity exp(m H), where m counts repetitions."""
    m = len(rows)
    full = (1 << n)-1
    counts = {s: Counter(x & s for x in rows) for s in subsets(full)}
    products = {s: prod(z**z for z in c.values()) for s, c in counts.items()}
    for s, c in counts.items():
        v = s.bit_count()
        heavy = {x for x, z in c.items() if z * 4**v >= m}
        assert m - sum(c[x] for x in heavy) <= Fraction(m, 2**v)
        assert sum(len({x & t for x in heavy}) == 2**t.bit_count()
                   for t in subsets(s)) >= len(heavy)
        # Entropy bound in Section 2, clearing the denominator 2^v.
        assert (m**m)**(2**v) <= (2*len(heavy))**(m*2**v)*2**(v*m)*products[s]**(2**v)
    # Try every admissible deletion with B the parity of the two low bits.
    cond = {s: prod(z**z for z in Counter(
        ((x & 3).bit_count() % 2, x & s) for x in rows).values()) for s in subsets(full)}
    # For this audit choose tau = (ln 2)/3.
    def low(i, s):
        return cond[s]**3 <= 2**m * cond[s | i]**3
    def visit(s, removed):
        choices = [1 << j for j in range(n) if s >> j & 1 and low(1 << j, s ^ (1 << j))]
        if choices:
            return sum(visit(s ^ i, removed+[i]) for i in choices)
        assert cond[0]**3 >= 2**(m*s.bit_count())*cond[s]**3
        for i in reversed(removed):
            assert low(i, s)
            s |= i
        assert s == full
        return 1
    return visit(full, []), products


def pinning(n, products):
    # Conditional total correlation vs. sum of differences of increments.
    # Multiply exp(m * value) across permutations rather than taking logs.
    orders = list(permutations(1 << i for i in range(n)))
    diffs = [Fraction(1)]*n
    tests = 0
    for order in orders:
        s = 0
        for j, i in enumerate(order):
            diffs[j] *= Fraction(products[s], products[s | i])
            s |= i
    assert all(a >= b for a, b in zip(diffs, diffs[1:]))
    for k in range(2, n+1):
        for j in range(n-k+1):
            lhs = Fraction(1)
            for order in orders:
                s = sum(order[:j])
                block = order[j:j+k]
                lhs *= Fraction(products[s]**(k-1)*products[s | sum(block)],
                                prod(products[s | i] for i in block))
            assert lhs == diffs[j]**k/prod(diffs[j:j+k]) >= 1
            tests += 1
    return tests


def main():
    laws = paths = tests = 0
    for n in range(1, 4):
        for mask in range(1, 1 << (1 << n)):
            for mode in range(2):
                rows = [x for x in range(1 << n) if mask >> x & 1
                        for _ in range(1 + mode*x.bit_count())]
                paths_here, products = heavy_and_deletion(rows, n)
                tests += pinning(n, products)
                laws += 1
                paths += paths_here
    # Exercise the light-trace cutoff and longer permutations.
    for n in (4, 5):
        rows = [0]*(3*(1 << n)+1) + list(range(1 << n))
        paths_here, products = heavy_and_deletion(rows, n)
        tests += pinning(n, products)
        laws += 1
        paths += paths_here
    print(laws, "labelled samples checked for heavy traces on all projections")
    print(paths, "terminal deletion paths with the parity signal")
    print(tests, "exact conditional product identities over all orders")


if __name__ == "__main__":
    main()
