"""Exact comparisons for the stability note. Run with python3 check.py."""
from fractions import Fraction as Q
from functools import cache
from itertools import combinations_with_replacement


def log_bounds(x, terms=22):
    """Natural log via the positive series for 2 atanh((x-1)/(x+1))."""
    z = Q(x-1, x+1)
    lo = 2*sum(z**j / j for j in range(1, 2*terms, 2))
    return lo, lo + 2*z**(2*terms+1) / ((2*terms+1)*(1-z*z))


u, v = log_bounds(2)
s, t = log_bounds(3)
lam_lo, lam_hi = 3*s/(4*v)-1, 3*t/(4*u)-1
assert 0 < lam_lo < lam_hi < Q(19, 100)
p = Q(17, 40)
delta = ((1-2*p)*u - 2*lam_hi*p*(v-Q(1, 2))) / (1+3*v)
assert delta > Q("0.0237019")
assert 2*p*(1-delta) < Q("0.829854")
assert 2*p*(1-delta)*Q("1.20503") < 1
print("p <= 17/40, U = ln 2: delta > 0.0237019, rate < 0.829854, reciprocal > 1.20503")


@cache
def bits(m):
    """Enclose log2(m) using integer powers, exact for powers of two."""
    z = m**4096
    k = z.bit_length()-1
    return Q(k, 4096), Q(k + (z != 1 << k), 4096)


def families(n):
    for mask in range(1, 1 << (1 << n)):
        f = tuple(i for i in range(1 << n) if mask >> i & 1)
        if all(mask >> (a | b) & 1 for a, b in combinations_with_replacement(f, 2)):
            yield f


@cache
def frequencies(n, f):
    return tuple(Q(sum(a >> i & 1 for a in f), len(f)) for i in range(n))


def check(n, f, g):
    # Labels choose f or g equiprobably, with conditional uniform laws.
    ps = [(x+y)/2 for x, y in zip(frequencies(n, f), frequencies(n, g))]
    m = len(f)*len(g)
    upper_L = bits(m)[1]/2
    d = 2*sum(ps)-upper_L
    assert d >= 0
    if f == g:
        assert (3+2*lam_lo)*d >= sum(2*x*max(0, 1-2*x)**2 for x in ps)
    k = len({a | b for a in f for b in g})
    # J - L = (2 log2 k - log2 m)/4, which may be negative.
    gap = (2*bits(k)[0]-bits(m)[1])/4
    rhs = (1+3*u)*d + min(u*gap, v*gap)
    # Maximize (3) over every choice u_i in {0,ln 2}.
    lhs = sum(max(0, 2*x*(1-2*x)*v - 4*lam_lo*x*x*(u-Q(1, 2)))
              for x in ps if x < Q(1, 2))
    assert lhs <= rhs, (n, f, g)
    return k*k < m


fs = list(families(4))
assert len(fs) == 4959
for f in fs:
    check(4, f, f)
print("4 points:", len(fs), "nonempty union-closed families, (1) and (3)")
gs = list(families(3))
pairs = list(combinations_with_replacement(gs, 2))
negative = sum(check(3, f, g) for f, g in pairs)
assert negative > 0
print("3 points:", len(pairs), "unordered label pairs including repeats, (3),",
      negative, "with J < L")
