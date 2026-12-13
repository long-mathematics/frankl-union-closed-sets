"""Integer checks for the local frequency and counting statements."""

from fractions import Fraction as F
from itertools import combinations
from math import prod


def check(test):
    if not test:
        raise ArithmeticError('comparison failed')


def families(d):
    n = 2**d
    for word in range(1, 1 << n):
        rows = tuple(x for x in range(n) if word >> x & 1)
        if all(word >> (x | y) & 1 for x, y in combinations(rows, 2)):
            yield rows


def local():
    # z = 26/27. Store the local maximum multiplied by 27**d.
    rho = {}
    for d, alpha in enumerate((F(1, 2), F(1, 2), F(4, 9), F(2, 5)), 1):
        fams = list(families(d))
        top = (1 << d)-1
        complete = [f for f in fams if top in f]
        mean = min(F(sum(x.bit_count() for x in f), d*len(f)) for f in complete)
        check(mean == alpha)
        print("d =", d, "families =", len(fams), "with top =", len(complete),
              "minimum =", mean)
        if d > 3:
            continue
        wt = [26**x.bit_count()*27**(d-x.bit_count()) for x in range(1 << d)]
        rho[d] = max(F(sum(wt[x] for x in f), len(f)+(top not in f)) for f in fams)
        val = rho[d]/27**d
        # (26/27)**(17*d/40) / val > 2**(d/1890)
        e = 7560
        check(F(26, 27)**(17*d*e//40) > 2**(d*e//1890)*val**e)
        print("R =", val, "gain above", F(d, 1890), "bits")
    return rho


def petals(rows, start=0, used=0):
    yield ()
    for j in range(start, len(rows)):
        row = rows[j]
        if not row & used:
            for tail in petals(rows, j+1, row | used):
                yield (row,) + tail


def finite(rho):
    # Test the two finite bounds against explicit expansions and core subsets.
    n = 4
    masks = range(1 << n)
    # Cache the comparisons for the various partitions of a support.
    costs = {(u, x): 26**(u & x).bit_count()*27**(u & ~x).bit_count()
             for u in masks for x in masks}
    scale = {}
    trials = 0
    mixed = 0
    for f in families(n):
        lhs = [sum(costs[u, x] for x in f) for u in masks]
        for core in masks:
            lift = {x & ~t for x in f for t in masks if not t & ~core}
            rows = sorted({x & ~core for x in f if 1 <= (x & ~core).bit_count() <= 3})
            for pat in petals(rows):
                if not pat:
                    continue
                expanded = set(f)
                for p in pat:
                    expanded.update({x | p for x in expanded})
                check(expanded <= lift)
                shape = tuple(sorted(p.bit_count() for p in pat))
                if shape not in scale:
                    scale[shape] = prod(rho[d] for d in shape)
                factor = scale[shape]
                check(lhs[sum(pat)]*factor.denominator <= len(expanded)*factor.numerator)
                trials += 1
                if core and len(pat) >= 2 and not any(
                        all((t | p) in f for p in pat) for t in masks if not t & ~core):
                    mixed += 1
    check(mixed > 0)
    print("Four points, finite comparisons =", trials,
          "including", mixed, "with no common core trace")


def constructions():
    for d, count in ((4, 12), (5, 10), (6, 12), (7, 21)):
        top = (1 << d)-1
        tags = (1 << count)-1
        f = {(0, 0), (top, 0)}
        for j in range(count):
            a, b = 1 << (j % d), 1 << ((j+1) % d)
            for x in (0, a, b, a | b, top):
                f.add((x, tags ^ (1 << j)))
        f.update((x, tags) for x in range(1 << d))
        check(len(f) == 2+5*count+(1 << d))
        check(all((a | b, s | t) in f for (a, s), (b, t) in combinations(f, 2)))
        freq = {F(sum((x >> i) & 1 for x, _ in f), len(f)) for i in range(d)}
        expected = F(1 + 2**(d-1) + count + 4*count//d, len(f))
        check(freq == {expected} and expected < F(17, 40))
        check(all(2*sum((t >> i) & 1 for _, t in f) > len(f) for i in range(count)))
        print("block =", d, "tags =", count, "rows =", len(f),
              "frequency =", expected)


if __name__ == '__main__':
    finite(local())
    constructions()
