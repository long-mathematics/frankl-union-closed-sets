"""Exact small checks for pivotal.md and markers.md. Python 3.10+."""
from functools import cache
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def families(n):
    """Use descending masks. At inclusion all strictly larger unions are decided."""
    def visit(i, chosen, mask):
        if i == 0:
            yield mask | 1
            return
        yield from visit(i-1, chosen, mask)
        if all(x | i == x or x | i == i or mask >> (x | i) & 1 for x in chosen):
            yield from visit(i-1, chosen+(i,), mask | (1 << i))
    yield from visit((1 << n)-1, (), 0)


def rows(n, mask):
    return [x for x in range(1 << n) if mask >> x & 1]


def maxima(n, F):
    return [max((x for x in F if x & ~y == 0), default=None) for y in range(1 << n)]


def stability(n):
    count = 0
    sub = [rows(n, g) for g in range(1 << (1 << n))]
    for a in families(n):
        for mask in (a, a-1):
            if not mask:
                continue
            A = sub[mask]
            M = maxima(n, A)
            fibres = {x: {y ^ x for y, z in enumerate(M) if z == x} for x in A}
            for x, y in product(A, repeat=2):
                if x & ~y == 0:
                    assert fibres[y] <= fibres[x]
            for g, G in enumerate(sub):
                if any(not (g >> (z | x) & 1) for z in G for x in A):
                    continue
                q = sum(any(z & ~y == 0 for z in G) for y in range(1 << n))
                cost = sum(1 << (n - (z ^ M[z]).bit_count())
                           for z in G if M[z] is not None)
                assert len(A)*q <= cost
                assert 2*cost <= (len(G)+(g & mask).bit_count()) << n
                count += 1
    return count


def upward(n):
    N = 1 << n
    up = [sum(1 << y for y in range(N) if not x & ~y) for x in range(N)]
    table = [0]
    for h in up:
        table += [g | h for g in table]
    return [x.bit_count() for x in table]


def splitter(n, i):
    # A lookup per half of the family mask returns the two slices packed
    # consecutively, with all rows of the 0 slice in the low half.
    half = 1 << (n-1)
    lo, hi = [0], [0]
    for x in range(2*half):
        y = (x & ((1 << i)-1)) | ((x >> (i+1)) << i) | (((x >> i) & 1)*half)
        table = lo if x < half else hi
        table += [v | (1 << y) for v in table]
    return lo, hi


@cache
def scalar(half, a, b, e, q):
    s = a+b-e
    assert 2*a*q <= (b+e)*half
    assert s*q <= b*half
    assert (a+b)**(2*half) >= (a*s)**half << (2*q)


def blocks(n, F):
    # Equal columns are one block. If all combinations occur,
    # the row count attains the maximum for those columns.
    cols = [tuple(x >> i & 1 for x in F) for i in range(n)]
    cols = [c for c in cols if any(c)]
    return len(F) == 1 << len(set(cols)) and all(cols.count(c) <= 2 for c in cols)


def toggles(n, F):
    # Make every nonempty row a mask. Compare all neighboring outputs.
    gen = [sum(1 << j for j, x in enumerate(F) if x >> i & 1) for i in range(n)]
    out = [0]
    for g in gen:
        out += [x | g for x in out]
    assert len(set(out)) == len(F)
    return sum(out[x] != out[x | 1 << i] for x in range(1 << n) for i in range(n))


def pivotal(n):
    up = upward(n-1)
    half = 1 << (n-1)
    low = (1 << half)-1
    split = [splitter(n, i) for i in range(n)]
    powers = [m**half for m in range(2*half+1)]
    count = equal = 0
    for mask in families(n):
        m = mask.bit_count()
        l, h = mask & low, mask >> half
        total = 0
        for lo, hi in split:
            y = lo[l] | hi[h]
            A, B = y & low, y >> half
            q = up[B]
            scalar(half, A.bit_count(), B.bit_count(), (A & B).bit_count(), q)
            total += q
        assert powers[m] >= 1 << total
        tight = powers[m] == 1 << total
        if n <= 4 or tight:
            F = rows(n, mask)
            assert sum(x.bit_count() for x in maxima(n, F)) == total
            assert toggles(n, F) == total
            assert blocks(n, F) == tight
        count += 1
        equal += tight
    # Expected tight count by singleton, unused or paired first point.
    @cache
    def expected(k):
        return (1 << k) if k < 2 else 2*expected(k-1)+(k-1)*expected(k-2)
    assert equal == expected(n)
    return count, equal


def markers(n):
    count = 0
    for D in product(*[[s for s in range(1 << n) if s >> i & 1] for i in range(n)]):
        out = {tuple(bool(x & s) for s in D) for x in range(1 << n)}
        num = sum(1 << (n-s.bit_count()) for s in D)
        assert len(out)**(1 << (n-1)) >= 1 << num
        count += 1
    return count


if __name__ == "__main__":
    for n in range(1, 4):
        print("Points", n, "stable pairs", stability(n))
    for n in range(1, 5):
        print("Bits", n, "marker systems", markers(n))
    for n in range(1, 6):
        count, eq = pivotal(n)
        print("Points", n, "families", count, "splits", n*count, "tight", eq)
    print("PASS")
