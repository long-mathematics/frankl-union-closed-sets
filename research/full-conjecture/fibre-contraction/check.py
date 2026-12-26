"""Finite checks of the fibre stability note. Only integer and rational comparisons."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb, factorial, prod

if not __debug__:
    raise RuntimeError("run with assertions enabled")

stats = Counter()


def power(f, n, k):
    return {sum(x << (n*j) for j, x in enumerate(xs)) for xs in product(f, repeat=k)}


def fibres(f, s):
    return Counter(x & s for x in f)


def weight(hist):
    # If N = sum hist, this is exp(N times the uniform conditional entropy).
    return prod(b**b for b in hist.values())


def allocations(f, n):
    den = len(f)*factorial(n)
    r = [Q(1)]*n
    for order in permutations(range(n)):
        mask = 0
        old = weight(fibres(f, mask))
        for i in order:
            mask |= 1 << i
            new = weight(fibres(f, mask))
            r[i] *= Q(old, new)
            old = new
    assert prod(r) == len(f)**den
    assert all(1 < x <= 2**den for x in r)
    return den, r


def ball(k, t):
    return sum(comb(k, j) for j in range(min(k, t)+1))


def check_extension(f, n, k):
    # Budget 1/2. For each tested family the radii are computed without logarithms.
    den, r = allocations(f, n)
    groups = [sum(1 << (i+n*j) for j in range(k)) for i in range(n)]
    radii = [max(t for t in range(k+1)
                 if ball(k, t)**(den*n) * 2**den <= x**(k*n)) for x in r]
    a = power(f, n, k)
    b = {y for y in range(1 << (n*k))
         if all((mask & ~y).bit_count() <= t for mask, t in zip(groups, radii))}
    assert 2*len(b) <= len(a)
    assert len(b) == prod(ball(k, t) for t in radii)
    g = a | b
    assert all((x | y) in g for x in g for y in g)
    extra = len(g)-len(a)
    stats["extensions"] += 1
    stats["extensions with nontrivial overlap"] += int(0 < extra < len(b))
    for s in range(1 << (n*k)):
        ds = [(mask & ~s).bit_count() for mask in groups]
        top = prod(ball(d, t) for d, t in zip(ds, radii))
        bg, gg, ag = (fibres(rows, s) for rows in (b, g, a))
        assert max(bg.values()) == top == bg[s] <= gg[s]
        assert top**k >= prod(ball(k, t)**d for d, t in zip(ds, radii))
        assert weight(ag)**den <= prod(x**d for x, d in zip(r, ds))**len(a)
        # Exponentiate the split by the true label entropy, before rounding to log 2.
        assert weight(gg)*len(a)**len(a)*extra**extra <= (
            len(g)**len(g)*weight(ag)*top**extra)
        for y in gg:
            zs = [(s & mask & ~y).bit_count() for mask in groups]
            assert bg[y] == prod(ball(d, t-z) for d, t, z in zip(ds, radii, zs))
            if all(2*z <= t for z, t in zip(zs, radii)):
                # Direct adjacent-term version. A block with t=0 then has z=0.
                factor = prod(Q(t+2*k, t)**z for t, z in zip(radii, zs) if z)
                assert bg[y]*factor >= top
            stats["trace cells"] += 1
        if all(d <= t for d, t in zip(ds, radii)):
            assert weight(gg) <= top**len(g) and top == 2**sum(ds)
            stats["full top projections"] += 1
        stats["projections"] += 1


def test_lower():
    # Deliberately allow arbitrary additions, including those that break closure.
    a = power({0, 1, 3}, 2, 2)
    free = sorted(set(range(16))-a)
    for flags in range(1 << len(free)):
        g = a | {x for i, x in enumerate(free) if flags & (1 << i)}
        t = Q(len(g)-len(a), len(a))
        for mask in [2, 10]:
            h = fibres(g, mask)
            j = mask.bit_count()
            assert len(h) == 2**j
            for s in range(2, 5):
                u = Counter({0: 1})
                for _ in range(s):
                    nxt = Counter()
                    for x, count in u.items():
                        for y, mult in h.items():
                            nxt[x | y] += count*mult
                    u = nxt
                total = len(g)**s
                assert sum(u.values()) == total
                # Direct drop >= log(2) times the expected increase in
                # Hamming weight, minus log(1 + t*3**j).
                shift = sum(y.bit_count()*(u[y]-h[y]*len(g)**(s-1)) for y in h)
                ratio = Q(weight(h)**(len(g)**(s-1)), prod(h[y]**u[y] for y in h))
                assert ratio*(1+t*3**j)**total >= 2**shift
                assert Q(shift, total) >= j*(Q(2, 9)-t)
                stats["lower-bound comparisons"] += 1


def distinguish_joins():
    f = {0, 3, 5, 7, 15}
    cells = {y: {x for x in f if x & 3 == y} for y in fibres(f, 3)}
    assert {x | y for x in cells[1] for y in cells[3]} == {7, 15} < cells[3]
    stats["strict join inclusions"] += 1


def main():
    for n in [1, 2, 3]:
        for word in range(1 << (2**n)):
            f = {x for x in range(2**n) if word & (1 << x)}
            if 2**n-1 not in f or any(all(x & (1 << i) for x in f) for i in range(n)):
                continue
            if not all(x | y in f for x in f for y in f):
                continue
            stats["base families"] += 1
            for k in [2, 3]:
                check_extension(f, n, k)
    # Include larger radii and a nonconstant twin pair.
    for k in (4, 5, 6):
        check_extension({0, 1, 3}, 2, k)
        check_extension({0, 3}, 2, k)
    test_lower()
    distinguish_joins()
    for key in sorted(stats):
        print(f"{key} = {stats[key]}")
    print("All exact finite checks passed.")


if __name__ == "__main__":
    main()
