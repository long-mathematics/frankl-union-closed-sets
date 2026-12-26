"""Exact arithmetic checks for the biased cube paper. Python 3.10+."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, prod


def require(test):
    if not test:
        raise AssertionError("check failed")


p, q, T = map(F, ('.47', '.53', '.049'))
v = p * q
bands = [
    tuple(map(F, row.split())) for row in (
        '.47 .49 3 .787',
        '.49 .495 2.5 .852',
        '.495 .499 2.36 .976',
        '.499 .50 2.30 .996',
    )
]


def K(d):
    return 2 * d * (d - p) / v


def ln_bounds(x):
    # log(x)=2*atanh((x-1)/(x+1)); arguments here are at least 1.
    require(x >= 1)
    y = (x - 1) / (x + 1)
    n = 80
    value = 2 * sum(y**k/k for k in range(1, 2*n, 2))
    return value, value + 2*y**(2*n+1)/((2*n+1)*(1-y*y))


def density():
    half = F('.5')
    require(K(half) < F('.1205'))
    require(1 / (2*ln_bounds(1/p)[1]) > F('.66'))
    # A constraint on each pure section.
    require(q*F('.19')/(p-q*F('.19')) < F('.273'))
    u = F('.215')
    t = F('.66') * ln_bounds(1/u)[0]
    require(t > 1 and t*u/(1-u) > F('.273'))
    require((half-F('.19'))/p < F('.66'))
    for x in map(F, ('.141', '.66')):
        require(x*(1-x) > F('.1205'))
    # Excluding a negative mixed difference of magnitude at least .9.
    require(F('.31')/p**2 < F('1.41'))
    for c in map(F, ('.9', '1.41')):
        require(q*q*c+(1-c)*(2-c)/2 < F('.308'))
    require((4*p-2*p)/v > 2*v)
    require(K(F('.493'))-2*v*(F('.493')-F('.308')) < 0)
    require(K(half)-2*v*(half-F('.308')) < F('.025'))
    require(F('.025')/(1-F('.141')) < F('.03'))
    require(half-F('.9')*p*p < F('.302'))
    require(half+F('.03')*q-F('.9')/4 < F('.302'))
    require(half-F('.03')*q-F('1.41')*q/2 > F('.10'))
    require(F('.507')+F('.03')*q-F('.9')*p/2 < F('.32'))
    u = F('.302')
    require(q*u/(p-q*u) < F('.52'))
    require(u-F('.66')*u*ln_bounds(1/u)[0] < F('.064'))
    for a in map(F, ('.10', '.32')):
        require(F('.52')*a-F('.66')*a*ln_bounds(1/a)[0] < -F('.074'))
    require(q*F('.064')-p*F('.074') < 0)
    print("Section bounds and exclusion of large mixed differences passed.")


def charge(d, c):
    return 2*d - 2*q*q*c - (1-c)*(2-c)


def pairs():
    tables = 0
    for a, b, c, d in product(range(2), repeat=4):
        if d > b+c:
            continue
        tables += 1
        z = d-b-c+a
        require(z <= a)
        special = int((a, b, c, d) == (0, 1, 1, 1))
        require(d <= special + (z+1)*(z+2)//2)
    require(tables == 14)
    for low, high, C, _ in bands:
        c0 = (1-low)/(1-q*q)
        require(F(2, 3) <= c0 <= F('.9'))
        require(c0/(1-c0) <= C)
        for c in (c0, F('.9')):
            require(charge(low, c)*C >= c*c)
    require(v*F('.27')*F('.73') > T)
    for c in map(F, ('.73', '.9')):
        require(v*charge(F('.48'), c) > T)
        require(v*charge(p, c) > F('.046'))
    require(K(F('.48')) < F('.039'))
    print("All 14 local tables and four pair bounds passed.")


def trig():
    # The alternating series at 1/5 and 1/239 certify Archimedes' bounds.
    def at(x, n):
        return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
    pl, pu = F('3.14'), F(22, 7)
    require(pl < 16*at(F(1, 5), 6)-4*at(F(1, 239), 5))
    require(pu > 16*at(F(1, 5), 5)-4*at(F(1, 239), 6))
    b = F('.27')
    x = b*pl
    sine = sum((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(6))
    require(sine > 0 and 2*(sine/b)**2 > F('15.4'))
    x2 = 4*pu**2*T
    cosine = sum((-1)**j*x2**j/factorial(2*j) for j in range(6))
    require(cosine > F('.178'))
    x = F('15.4')*F('2.30')*T
    require(sum(x**j/factorial(j) for j in range(10))*F('.178') > 1)
    print("Characteristic function constants passed.")


def totals():
    require(3*K(F('.5')) < 8*T)
    for low, high, C, asserted in bands:
        max_score = 0
        for s in range(8):
            A = [0]*5 + [(C-2)/4, (3*C-3)/6, (6*C-4)/8]
            # After k=7 the available h no longer increase.
            for k in range(3, 9):
                for h in range(min(k, s)+1):
                    R = 1+C*(comb(h, 2)+k-h)-(1+3*C)*(k-2)
                    require(R <= 2*(k-3)*A[s])
            bound = (1+3*C)*K(high) + A[s]*(3*K(high)-s*T)
            max_score = max(max_score, bound)
        require(max_score < asserted < 1)
        print(f"Band [{low}, {high}]: upper bound {max_score} < {asserted}.")

def families(n):
    # At each new mask its unions with larger selected masks are fixed.
    used = set()

    def visit(x):
        if x < 0:
            yield tuple(used)
            return
        yield from visit(x - 1)
        if all(x | y in used for y in used):
            used.add(x)
            yield from visit(x - 1)
            used.remove(x)

    yield from visit((1 << n) - 1)


def small():
    for n in range(1, 5):
        cube = range(1 << n)
        bits = tuple(1 << i for i in range(n))
        expected = {frozenset(cube)}
        expected.update(frozenset(x for x in cube if not x & b)
                        for b in bits)
        expected.update(frozenset(x for x in cube
                                  if bool(x & i) == bool(x & j))
                        for i, j in combinations(bits, 2))
        patterns = list(families(n))
        passed = tests = 0
        for probs in product([47, 49, 50], repeat=n):
            w = [prod(a if x & b else 100-a for a, b in zip(probs, bits))
                 for x in cube]
            found = set()
            for family in patterns:
                tests += 1
                mass = sum(w[x] for x in family)
                if 2*mass < 100**n:
                    continue
                if any(100*sum(w[x] for x in family if x & b) > a*mass
                       for a, b in zip(probs, bits)):
                    continue
                found.add(frozenset(family))
                passed += 1
            require(found == expected)
        print(f"n={n}: {len(patterns)} families including the empty family,"
              f" {tests} tests, {passed} satisfying the hypotheses.")


if __name__ == "__main__":
    density()
    pairs()
    trig()
    totals()
    small()
