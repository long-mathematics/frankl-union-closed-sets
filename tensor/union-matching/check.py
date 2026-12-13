"""Independent integer and polynomial checks for union-matching."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations


def check(test):
    if not test:
        raise ArithmeticError("failed check")


def addrow(a, b, top, labels):
    return [e for e in labels if ((top ^ b) | e) == a]


def compare(top, labels):
    # Monomials are encoded by exponent vectors packed into 4-bit digits.
    # No exponent exceeds eight. Expand the signed determinant by rows,
    # keeping track of the already used columns.
    up = [x for x in range(top+1) if any((x & y) == y for y in labels)]
    size = len(up)
    det = {0: Counter({0: 1})}
    for a in up:
        nxt = {}
        choices = [addrow(a, b, top, labels) for b in up]
        for used, coeffs in det.items():
            for j, entries in enumerate(choices):
                if not entries or used >> j & 1:
                    continue
                sign = (-1)**((used >> (j+1)).bit_count())
                c = nxt.setdefault(used | (1 << j), Counter())
                for e in entries:
                    for t, count in coeffs.items():
                        c[t + (1 << (4*e))] += count*sign
        det = nxt
    rhs = Counter({0: (-1)**sum((top ^ y).bit_count() for y in up)})
    for y in up:
        q = Counter()
        for e in labels:
            if y & e == e:
                for t, count in rhs.items():
                    q[t + (1 << (4*e))] += count
        rhs = q
    check(det[(1 << size)-1] == rhs)
    return len(rhs)


def formal():
    cases = terms = 0
    for n in range(4):
        for mask in range(1 << (1 << n)):
            labels = [x for x in range(1 << n) if mask >> x & 1]
            terms += compare((1 << n)-1, labels)
            cases += 1
    print("Formal determinants =", cases, "nonzero monomials =", terms)


def families(d):
    for word in range(1, 1 << (1 << d)):
        pts = [x for x in range(1 << d) if word >> x & 1]
        if all(word >> (x | y) & 1 for x, y in combinations(pts, 2)):
            yield pts


def score(d, s):
    return min((F(j * (1 << j), 2*d) + s)/((1 << j)+s) for j in range(d))


def small():
    for d in range(1, 5):
        top = (1 << d)-1
        count = 0
        for a in families(d):
            total = sum(x.bit_count() for x in a)
            for j in range(d+1):
                # Clear the denominator 2d at p = j/(2d).
                v = 2*total - j*len(a)
                lo = min((i-j)*(1 << i) for i in range(d))
                check(v >= lo + (2*d-j)*(top in a))
                count += 1
        print("d =", d, "linear score checks =", count, "at full coverage", score(d, F(1)))


def all_cores():
    # Read intervals in the complement of the designated core.
    table = {}
    for c in range(1, 16):
        V = [x for x in range(16) if not x & c]
        table[c] = (V, [(a, b, [x for x in V if a & x == a and b & x == x])
                        for a in V for b in V if a & b == a])
    cores = cells = tight = 0
    for f in families(4):
        for c, (V, intervals) in table.items():
            H = {x ^ c for x in f if x & c == c}
            W = {x & ~c for x in f}
            up = {x for x in V if any((x & e) == e for e in H)}
            for a, b, rows in intervals:
                check(sum(x in H for x in rows) >=
                      sum(x in W and (a | (b ^ x)) in up for x in rows))
                cells += 1
            freq = F(sum((x & c).bit_count() for x in f), c.bit_count()*len(f))
            target = score(c.bit_count(), F(len(up), len(V)))
            check(freq >= target)
            tight += freq == target
            cores += 1
    print("Four points, core tests =", cores, "tight =", tight, "intervals =", cells)


if __name__ == '__main__':
    formal()
    small()
    all_cores()
