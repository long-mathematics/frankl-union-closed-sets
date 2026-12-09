#!/usr/bin/env python3
"""Exact checks for positive marginal repair and its entropy bounds.

Uses only the Python standard library.  Entropy enclosures are rational;
reported decimal endpoints are rounded outward.
"""
from fractions import Fraction as F
from itertools import combinations


def log_bounds(x, terms=60):
    x = F(x)
    assert x > 0
    if x < 1:
        lo, hi = log_bounds(1 / x, terms)
        return -hi, -lo
    k = max(0, x.numerator.bit_length() - x.denominator.bit_length())
    x /= 1 << k
    if x < 1:
        x *= 2
        k -= 1
    assert 1 <= x <= 2
    precision = 100
    floor, remainder = divmod(x.numerator << precision, x.denominator)
    xl = F(floor, 1 << precision)
    xu = F(floor + bool(remainder), 1 << precision)

    def series(y):
        z = (y - 1) / (y + 1)
        power, total = z, F(0)
        for j in range(terms):
            total += 2 * power / (2*j + 1)
            power *= z*z
        tail = 2 * power / ((2*terms + 1) * (1-z*z))
        return total, total + tail

    a, _ = series(xl)
    _, b = series(xu)
    c, d = series(F(2))
    return a + k*c, b + k*d


def entropy_bounds(p):
    assert all(x >= 0 for x in p) and sum(p) == 1
    lo, hi = F(0), F(0)
    for x in p:
        if x:
            a, b = log_bounds(x)
            lo -= x*b
            hi -= x*a
    return lo, hi


def kl_bounds(p, q):
    assert sum(p) == sum(q) == 1
    lo, hi = F(0), F(0)
    for a, b in zip(p, q):
        assert a >= 0 and b > 0
        if a:
            x, y = log_bounds(a/b)
            lo += a*x
            hi += a*y
    return lo, hi


def rows(matrix):
    return [sum(row) for row in matrix]


def cols(matrix):
    return [sum(row[j] for row in matrix) for j in range(len(matrix[0]))]


def flat(matrix):
    return [v for row in matrix for v in row]


def tv(p, q):
    return sum(abs(a-b) for a, b in zip(p, q)) / 2


def chi2(p, q):
    return sum((a-b)**2/b for a, b in zip(p, q))


def rank(matrix):
    a = [[F(x) for x in row] for row in matrix]
    r = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        scale = a[r][j]
        a[r] = [v/scale for v in a[r]]
        for i in range(r+1, len(a)):
            scale = a[i][j]
            a[i] = [v-scale*w for v, w in zip(a[i], a[r])]
        r += 1
    return r


def determinant(matrix):
    if not matrix:
        return F(1)
    return sum((-1)**j * matrix[0][j] * determinant(
        [[row[k] for k in range(len(matrix)) if k != j] for row in matrix[1:]])
        for j in range(len(matrix)))


def assert_psd_small(matrix):
    n = len(matrix)
    assert all(matrix[i][j] == matrix[j][i] for i in range(n) for j in range(n))
    for size in range(1, n+1):
        for ids in combinations(range(n), size):
            assert determinant([[matrix[i][j] for j in ids] for i in ids]) >= 0


def fill(P, Q):
    d = [p-r for p, r in zip(P, rows(Q))]
    e = [p-s for p, s in zip(P, cols(Q))]
    assert all(v >= 0 for v in d+e)
    beta = sum(d)
    assert beta == sum(e)
    if not beta:
        return Q, beta
    repaired = [[Q[i][j] + d[i]*e[j]/beta for j in range(len(P))]
                for i in range(len(P))]
    return repaired, beta


def repair(P, pi, symmetric=False):
    n = len(P)
    r = rows(pi)
    f = [min(F(1), P[i]/r[i]) if r[i] else F(1) for i in range(n)]
    if symmetric:
        assert all(pi[i][j] == pi[j][i] for i in range(n) for j in range(n))
        Q = [[f[i]*pi[i][j]*f[j] for j in range(n)] for i in range(n)]
    else:
        Q = [[f[i]*pi[i][j] for j in range(n)] for i in range(n)]
        s = cols(Q)
        g = [min(F(1), P[j]/s[j]) if s[j] else F(1) for j in range(n)]
        Q = [[Q[i][j]*g[j] for j in range(n)] for i in range(n)]
    repaired, beta = fill(P, Q)
    assert rows(repaired) == cols(repaired) == P
    assert sum(flat(repaired)) == 1 and all(x >= 0 for x in flat(repaired))
    assert all(Q[i][j] <= pi[i][j] for i in range(n) for j in range(n))
    assert tv(flat(repaired), flat(pi)) <= beta
    assert rank(repaired) <= rank(pi) + 1
    assert beta <= tv(rows(pi), P) + tv(cols(pi), P)
    return repaired, Q, beta


def matrix_checks():
    P = [F(1, 3)] * 3
    cases = [
        [[F(1), F(0), F(0)], [F(0)]*3, [F(0)]*3],
        [[F(0), F(1, 2), F(0)], [F(0), F(0), F(1, 3)], [F(1, 6), F(0), F(0)]],
        [[F(1, 9)]*3 for _ in range(3)],
    ]
    for pi in cases:
        repair(P, pi)
    vectors = [[F(1), F(2), F(0)], [F(0), F(1), F(1)]]
    gram = [[sum(v[i]*v[j] for v in vectors) for j in range(3)] for i in range(3)]
    mass = sum(flat(gram))
    pi = [[x/mass for x in row] for row in gram]
    new, _, beta = repair(P, pi, symmetric=True)
    assert_psd_small(pi)
    assert_psd_small(new)
    assert beta*beta <= chi2(rows(pi), P)
    print("Exact positive/PSD/rank repair checks passed, including zero rows.")


def outward_decimal(lo, hi, digits=12):
    scale = 10**digits
    a = lo.numerator * scale // lo.denominator
    b = -((-hi.numerator * scale) // hi.denominator)
    return f"[{a // scale}.{a % scale:0{digits}d}, {b // scale}.{b % scale:0{digits}d}]"


def entropy_witness():
    P = [F(5999, 10000), F(4001, 10000)]
    pi = [[F(4601, 10000), F(1399, 10000)],
          [F(1399, 10000), F(2601, 10000)]]
    new, Q, beta = repair(P, pi, symmetric=True)
    assert_psd_small(pi)
    assert_psd_small(new)
    assert chi2(rows(pi), P) == F(1, 24001999)
    assert beta == F(71995399, 360000000000)
    reference = [a*b for a in P for b in P]
    dp = kl_bounds(flat(pi), reference)
    dn = kl_bounds(flat(new), reference)
    hp = entropy_bounds(P)
    hout = entropy_bounds([pi[0][0], 1-pi[0][0]])
    hnew = entropy_bounds([new[0][0], 1-new[0][0]])
    hb = entropy_bounds([beta, 1-beta])
    lb = log_bounds(1/beta)
    l2 = log_bounds(2)
    proposal_lo = hout[0] - dp[1]/10 - hp[1]
    proposal_hi = hout[1] - dp[0]/10 - hp[0]
    loss_lo = beta*l2[0] + F(11, 10)*hb[0] + beta*lb[0]/5
    loss_hi = beta*l2[1] + F(11, 10)*hb[1] + beta*lb[1]/5
    actual_lo = hnew[0] - dn[1]/10 - hp[1]
    actual_hi = hnew[1] - dn[0]/10 - hp[0]
    assert proposal_lo - loss_hi > F(1, 200)
    assert actual_lo > proposal_hi - loss_lo
    assert dn[1] < dp[0] + hb[0] + 2*beta*lb[0]
    assert dn[1] < log_bounds(rank(new))[0]
    print("Exact .4001 repair witness passed.")
    print("  fixed-reference proposal objective:", outward_decimal(proposal_lo, proposal_hi))
    print("  repair loss:", outward_decimal(loss_lo, loss_hi))
    print("  certified lower bound:", outward_decimal(proposal_lo-loss_hi, proposal_hi-loss_lo))
    print("  actual repaired gain:", outward_decimal(actual_lo, actual_hi))


def quantitative_criterion():
    b = F(1, 10000)
    delta = F(1, 500)
    l2 = log_bounds(2)
    hb = entropy_bounds([b, 1-b])
    lb = log_bounds(1/b)
    margin = (delta-b)*l2[0] - F(11, 10)*hb[1] - b*lb[1]/5
    assert margin > 0
    print("Exact delta=.002, beta<=.0001 criterion passed for N>=2; margin >", float(margin))


def obstruction_checks():
    for n in [5, 10, 100, 1000]:
        m = n*n-3*n+4
        r = [F(1, m)]*2 + [F(n-1, m)]*(n-2)
        s = [F(2, m)] + [F(n-2, m)]*(n-1)
        U = [F(1, n)]*n
        assert sum(r) == sum(s) == 1
        assert chi2(r, U) == F(2*(n-2)**3, m*m)
        assert chi2(s, U) == F((n-1)*(n-4)**2, m*m)
    for epsilon in [F(1, 10), F(1, 1000), F(1, 1000000)]:
        alpha = 1-epsilon
        beta = epsilon*(2-epsilon)
        transition = [[1-epsilon/(2-epsilon), epsilon/(2-epsilon)],
                      [alpha/(2-epsilon), 1-alpha/(2-epsilon)]]
        assert rows(transition) == [F(1), F(1)]
        eigenvalue = transition[0][0]+transition[1][1]-1
        assert eigenvalue == (1-epsilon)/(2-epsilon)
        assert beta < 2*epsilon
    print("Exact Hall-defect and rare-class correlation obstruction checks passed.")


if __name__ == "__main__":
    matrix_checks()
    entropy_witness()
    quantitative_criterion()
    obstruction_checks()
