"""Checks for conditional-obstruction.md. Python 3.10+, integer and rational arithmetic."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import permutations, product
from math import comb, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def log_unit(n, d):
    """Enclose ln(n/d) for 1 <= n/d <= 2 using the atanh expansion."""
    assert d <= n <= 2*d
    scale = 10**100
    v = Q(n-d, n+d)
    # Use floors term by term with a common denominator.
    w, total, k = v, 0, 120
    for i in range(k):
        total += 2*scale*w.numerator // ((2*i+1)*w.denominator)
        w *= v*v
    rem = 2*w/((2*k+1)*(1-v*v))
    assert rem < Q(1, scale)
    return Q(total, scale), Q(total+k+1, scale)


def log_int(n):
    k = n.bit_length()-1
    return tuple(k*z+y for z, y in zip(log_unit(2, 1), log_unit(n, 1 << k)))


def margins(a):
    b = 1 << a
    m = b+1
    t = a*a*b+2*a+2
    x, r = Q(a*m, t), Q(b, 2*m)
    c2, c2up = log_int(2)
    L, L_up = log_int(m)
    p0 = 1-x*(1+(a-2)*r)
    assert p0 == Q(1, 2)+Q(1, t) and x*(1+a*r) <= Q(9, 16)
    assert t < m*m and a*a < m and a*x > 1
    # Start with actual class sizes, including the single enlarged class.
    loss = 0
    for i in range(a+1):
        u = 1 << i
        loss += comb(a, i)*((u+1)*log_int(u+1)[1]+(b-u)*log_int(u)[1])
    K = L-loss/(m*m)
    # H(projection) by its probabilities 1/m, 2/m, ..., 2/m.
    proj = (L + b*(L-c2up))/m
    proj_up = (L_up + b*(L_up-c2))/m
    C = K+a*r*proj
    J_up = L_up+2*a*r*proj_up
    assert (x*L-x*x*J_up)*m > x*x/3
    assert (x*x*C-p0*x*L_up)*m > x*x*a*c2up/3
    N = m**12
    eta = Q(1, m**10)
    eps = Q(1, m**4)
    assert 12*L_up+c2up <= N*eta
    assert m*m*eta <= 2*eps*eps
    first = x*(L-eta)
    more = max(x*x*J_up, Q(243, 256)*x*L_up)
    assert first-more > x*x/(4*m)
    assert N*(first-more) > t*c2up+5*L_up
    assert log_int(t+1)[1]*m**5 < N
    rho = Q(1, m**5)
    assert (1-rho)*p0 > Q(1, 2) and p0+eps+rho < Q(1, 2)+Q(2, t)
    # Direct per-block conditional entropy bound before simplifying errors.
    cond = x*x*((1-eps)**2*K-eta+a*r*((1-eps)*proj-eta))
    target = (Q(1, 2)+Q(a, 5*t))*(x*L_up+rho)
    assert (1-rho)**2*cond > target
    print(f"a={a} t={t} certified")


def subsets(mask):
    x = mask
    while x:
        yield x
        x = (x-1) & mask


def join(A, B):
    return {x | y for x in A for y in B}


def combine(parts, width):
    return {sum(x << (i*width) for i, x in enumerate(row)) for row in product(*parts)}


def add_log(terms, n, coefficient):
    d = 2
    while n > 1:
        while n % d == 0:
            terms[d] += coefficient
            n //= d
        d += 1


def conditional(A, B):
    # Prime coefficients of H(X union Y | Y), with X in A, Y in B.
    terms = Counter()
    add_log(terms, len(A), 1)
    hist = Counter()
    for y in B:
        hist.update(Counter(x | y for x in A).values())
    for f, count in hist.items():
        add_log(terms, f, Q(-f*count, len(A)*len(B)))
    return terms


def illustration():
    # a=1, N=3 and three list entries. Checks the construction identities,
    # without imposing the large example's frequency or margin hypotheses.
    P = {sum(x << (2*i) for i, x in enumerate(row))
         for row in product((0, 1, 3), repeat=3) if row.count(0) <= 1}
    assert len(P) == 20 and join(P, P) == P
    A = [P, {42}, {63}]
    perms = list(permutations(range(3)))
    Qs = [combine([A[p[i]] for p in perms], 6) for i in range(3)]
    F = set()
    for mask in subsets(7):
        W = {0}
        for j in range(3):
            if mask >> j & 1:
                W = join(W, Qs[j])
        size = 1
        for p in perms:
            Wp = {0}
            for j in range(3):
                if mask >> j & 1:
                    Wp = join(Wp, A[p[j]])
            size *= len(Wp)
        assert len(W) == size
        F.update(x | (mask << 36) for x in W)
    assert join(F, F) == F
    assert len({len(W) for W in Qs}) == 1
    for bit in range(36):
        lhs = sum(Q(sum(x >> bit & 1 for x in W), len(W)) for W in Qs)
        rhs = sum(Q(sum(x >> (bit % 6) & 1 for x in W), len(W)) for W in A)
        assert lhs == rhs
    total = Counter()
    for i, j in product(range(3), repeat=2):
        total.update(conditional(Qs[i], Qs[j]))
        for prime, v in conditional(A[i], A[j]).items():
            total[prime] -= len(perms)*v
    assert not any(total.values())
    print(f"small construction: rows={len(F)} closure, sizes, frequencies, entropies passed")


if __name__ == "__main__":
    for a in (16, 17, 20, 26, 32, 48, 64, 96, 128):
        margins(a)
    illustration()
