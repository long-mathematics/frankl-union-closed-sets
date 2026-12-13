"""Check the transport, majorization and separator calculations with fractions."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import prod


def check(claim):
    if not claim:
        raise ArithmeticError("failed check")


def subsets(f):
    return (a for k in range(len(f)+1) for a in combinations(f, k))


def closed(f):
    return all(i | j in f for i, j in combinations(f, 2))


def upper(a, f):
    return all(y in a for x in a for y in f if x | y == y)


@cache
def uppers(f):
    return [a for a in subsets(f) if a and upper(a, f)]


def fit(f, p):
    """Find a candidate and verify upward transport by the fractional cut test."""
    remaining = f
    v = {}
    while remaining:
        u = max(uppers(remaining), key=lambda a: sum(p[i] for i in a)/len(a))
        value = sum(p[i] for i in u)/len(u)
        for i in u:
            v[i] = value
        remaining = tuple(i for i in remaining if i not in u)
    check(sum(v.values()) == 1)
    check(all(v[i] <= v[j] for i in f for j in f if i | j == j))
    for a in uppers(f):
        check(sum(p[i] for i in a) <= sum(v[i] for i in a))
    for t in set(v.values()) | {Q(0)}:
        u = [i for i in f if v[i] > t]
        check(sum(p[i] for i in u) == sum(v[i] for i in u))
    return tuple(sorted(v.values(), reverse=True))


def M(v, t):
    return sum(min(x, t) for x in v)


@cache
def join(v, w):
    """Recover the sorted majorization join from slopes of the lesser M."""
    grid = sorted({Q(0), Q(1), *v, *w})
    points = set(grid)
    for left, right in zip(grid, grid[1:]):
        a = M(v, left)-M(w, left)
        b = M(v, right)-M(w, right)
        if a*b < 0:
            points.add(left+(right-left)*a/(a-b))
    grid = sorted(points)
    last, value = len(v), Q(0)
    z = []
    for left, right in zip(grid, grid[1:]):
        m = min(M(v, right), M(w, right))
        slope = (m-value)/(right-left)
        check(slope.denominator == 1 and 0 <= slope <= last)
        z += [left]*(last-int(slope))
        last = int(slope)
        value = m
    z = tuple(reversed(z+[Q(1)]*last))
    check(len(v) == len(z) == len(w) and sum(z) == 1)
    check(all(M(z, t) == min(M(v, t), M(w, t)) for t in points))
    # Independent characterization by least concave majorant of partial sums.
    envelope = [(0, Q(0))]
    for i in range(1, len(v)+1):
        envelope.append((i, max(sum(v[:i]), sum(w[:i]))))
        while len(envelope) >= 3:
            (a, x), (b, y), (c, t) = envelope[-3:]
            if (y-x)*(c-b) >= (t-y)*(b-a):
                break
            del envelope[-2]
    check(tuple(s for (a, x), (b, y) in zip(envelope, envelope[1:])
                for s in [(y-x)/(b-a)]*(b-a)) == z)
    return z


def run():
    families = laws = pairs = movements = strict = 0
    profiles = set()
    for f in subsets(tuple(range(8))):
        if len(f) <= 1 or not closed(f):
            continue
        families += 1
        seen = set()
        for k in (1, 2, 3, 4):
            for seq in combinations_with_replacement(f, k):
                cnt = Counter(seq)
                a = tuple(cnt)
                if not closed(a) or any(cnt[x] > cnt[y] for x in a for y in a
                                        if x | y == y):
                    continue
                seen.add(tuple(Q(cnt[x], k) for x in f))
        for a in subsets(f):
            if a and closed(a):
                seen.add(tuple(Q(int(i in a), len(a)) for i in f))
        vs = []
        for law in sorted(seen):
            p = dict(zip(f, law))
            v = fit(f, p)
            vs.append(v)
            profiles.add(v)
            laws += 1
            movements += v != tuple(sorted(law, reverse=True))
            check(all(M(v, x) >= M(law, x) for x in set(v+law)))
            if all(p[x] <= p[y] for x in f for y in f if x | y == y):
                check(v == tuple(sorted(law, reverse=True)))
        for v, w in combinations_with_replacement(vs, 2):
            z = join(v, w)
            pairs += 1
            strict += (z != v and z != w)
    print("Families, admissible laws, changes of sorted list", families, laws, movements)
    print("Distinct probability lists", len(profiles))
    print("Pairs, joins strictly above both lists in majorization", pairs, strict)


def examples():
    v = (Q(1, 4),)*4+(Q(0),)
    w = (Q(1, 2),)+(Q(1, 8),)*4
    z = join(v, w)
    check(z == (Q(1, 2),)+(Q(1, 6),)*3+(Q(0),))
    # Compare exp(8H) for both inputs and exp(6H) for the join.
    for p in (v, w):
        check(prod(x**int(-8*x) for x in p if x) == 4**8)
    check(prod(x**int(-6*x) for x in z if x) == 12**3)
    print("Equal-entropy example, exponential of twice the joint cap", 12)
    from itertools import chain
    # Compare both endpoints in the minimax step, including negative corrections.
    count = 0
    for d, p, g in product((Q(1, 3), Q(2, 5), Q(1, 2)),
                           (Q(i, 30) for i in range(31)),
                           chain((Q(i, 20) for i in range(41)), (Q(3), Q(10)))):
        a = p >= min(d*(2-g), 1-(1-d)*g)
        b = g+max((p-d)/d, (p-d)/(1-d))-1 >= 0
        check(a == b)
        count += 1
    print("Threshold comparisons", count)


def log_interval(n):
    # ln(n) = j ln(2) + ln(n/2^j), with both arguments at most 2.
    def partial(t):
        x = (t-1)/(t+1)
        s = 2*sum(x**k/k for k in range(1, 36, 2))
        return s, s+2*x**37/(37*(1-x*x))
    check(n >= 1)
    j = n.bit_length()-1
    return tuple(j*a+b for a, b in zip(partial(Q(2)), partial(Q(n, 2**j))))


log_interval = cache(log_interval)


def cuts():
    d = Q(40168055558, 10**11)
    for b, digit in [(Q(1, 2), 5104595), (Q(17, 40), 8838905)]:
        check(3-2*b/d > Q(digit, 10**7))
    for m, deg, threshold in [(401, 200, 13), (401, 170, 37),
                              (501, 250, 15), (501, 212, 43),
                              (1001, 500, 21), (1001, 425, 77)]:
        # Assumes the empty row, so the separator contains it and the top.
        tests = 0
        for size in range(3, threshold, 2):
            a = (m-size)//2
            for r in range(1, size):
                # For upper sets with intersection r and sizes at least a+r.
                left = Q(deg+r, 2*(a+r))
                ratio = log_interval(r)[1]/log_interval(a+r)[0]
                check(left < d*(3-ratio)/2)
                tests += 1
        # Show where this particular test ceases to exclude a size.
        r = threshold-1
        a = (m-threshold)//2
        ratio = log_interval(r)[0]/log_interval(a+r)[1]
        check(Q(deg+r, 2*(a+r)) >= d*(3-ratio)/2)
        print("Rows, degree cap, separator lower bound, tests", m, deg, threshold, tests)


if __name__ == "__main__":
    run()
    examples()
    cuts()
