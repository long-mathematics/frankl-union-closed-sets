"""Integer tests for the normalized channel inequalities in closure.md."""

from fractions import Fraction as F
from math import comb


def check(test):
    if not test:
        raise ArithmeticError("failed verification")


def cases():
    n = 4
    masks = range(1 << n)
    problems = []
    for c in masks:
        for z in masks:
            if z & ~c:
                continue
            terms = []
            for x in masks:
                if z & ~x or x & ~c:
                    continue
                # Addition rate 3/4. Divide out 4^(-|C\\x|) in b_x.
                den_terms = [(1 << y, 3**((y ^ x).bit_count()))
                             for y in masks if not (x & ~y or y & ~c)]
                gap = (x ^ z).bit_count()
                terms.append((1 << x, 3**gap, 4**gap, den_terms))
            problems.append(terms)

    def passes(family):
        for terms in problems:
            a, b = 0, 1
            for mask, num, den, bigger in terms:
                if family & mask:
                    s = den * sum(w for j, w in bigger if family & j)
                    a, b = a*s + b*num, b*s
                    if a > b:
                        return False
        return True

    closed = 0
    for f in range(1, 1 << len(masks)):
        members = [x for x in masks if f & (1 << x)]
        uc = all(f & (1 << (x | y)) for x in members for y in members)
        check(uc == passes(f))
        closed += int(uc)
    print("Four points,", len(problems), "mask intervals, 65535 families,", closed, "closed")


def intervals():
    # Universal estimates in the text use only d and n. Check also the
    # exact count for each nonempty subset of one 17-point interval.
    for n in range(1, 33):
        k = 17*n
        check(40*n <= 2**k)
        for d in range(k):
            check(d+1 <= 2**d)
    for x in range(1, 1 << 17):
        left = (x & -x).bit_length()-1
        length = x.bit_length()-left
        check(18-length <= 18-x.bit_count())
    check(sum(comb(17, i) for i in range(1, 18)) == (1 << 17)-1)
    check(F(3, 23) < F(1, 2))
    print("Interval counts checked on 131071 nonempty subsets and sizes through 1280")


if __name__ == "__main__":
    cases()
    intervals()
