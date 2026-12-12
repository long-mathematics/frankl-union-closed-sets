"""Exact comparisons for one-exception.md. Python 3.10 or later."""
from collections import Counter
from itertools import product
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def upsets(n):
    # A mask can enter once all its one-point extensions are present.
    selected = set()

    def visit(mask):
        if mask < 0:
            yield tuple(sorted(selected))
            return
        yield from visit(mask-1)
        if all((mask | 1 << i) in selected for i in range(n) if not mask >> i & 1):
            selected.add(mask)
            yield from visit(mask-1)
            selected.remove(mask)

    yield from visit((1 << n)-1)


def sign(expr):
    # Linear forms in log2 of integers.
    x = prod(i**v for i, v in expr.items() if v > 0)
    y = prod(i**(-v) for i, v in expr.items() if v < 0)
    return (x > y)-(x < y)


def check(n, A, B):
    a, b = len(A), len(B)
    m = a+b
    F = A+tuple(y | (1 << n) for y in B)
    rows = set(F)
    assert m and all((x | y) in rows for x in F for y in F)
    d = [sum(x >> i & 1 for x in F) for i in range(n+1)]
    qa = [sum(not x >> i & 1 for x in A) for i in range(n)]
    qb = [sum(not x >> i & 1 for x in B) for i in range(n)]
    q = [m-t for t in d[:n]]
    assert all(qa[i]+qb[i] == q[i] and 2*q[i] <= m for i in range(n))

    # m^2 R and m^2 (G-L).
    loss = Counter()
    for y in F:
        for size in Counter(x | y for x in F).values():
            loss[size] += size
    gap = loss.copy()
    mask, prev = 0, 1
    for i in sorted(range(n+1), key=d.__getitem__, reverse=True):
        mask |= 1 << i
        count = len({x & mask for x in F})
        gap[count] -= m*(m-d[i])
        gap[prev] += m*(m-d[i])
        prev = count
    result = sign(gap)
    assert result >= 0
    assert (result == 0) == (m == 1 << sum(0 < t < m for t in d))

    if a and b:
        # m^2 times (3), after expanding the entropies.
        test = loss.copy()
        test[2] -= (m-2*b)*sum(q)+sum(x*(m-2*y) for x, y in zip(qa, q))
        test[m] -= m*b
        assert sign(test) >= 0

        # 2m^2 times (4).
        test = Counter({i: 2*v for i, v in loss.items()})
        test[2] -= 2*m*sum(q)
        test[m] -= 2*b*m
        test[a] += a*b
        test[b] += 2*b*b+a*b
        assert sign(test) >= 0
    return int(result == 0)


def main():
    for n in range(5):
        options = list(upsets(n))
        cases = equal = 0
        for A, B in product(options, repeat=2):
            if not A and not B:
                continue
            equal += check(n, A, B)
            cases += 1
        assert cases == len(options)**2-1
        print(f"base={n} upsets={len(options)} cases={cases} equal={equal}")
    tested = 0
    for a in range(2, 61):
        for b in range(1, a):
            # Scalar difference times 2(a+b)^2 for s=b/(a+b).
            test = Counter({a+b: 2*(a+b)*(b-a)})
            test[a] += 2*a*a+a*b
            test[b] -= 2*b*b+a*b
            assert sign(test) > 0
            tested += 1
    print("scalar comparisons", tested)


if __name__ == "__main__":
    main()
