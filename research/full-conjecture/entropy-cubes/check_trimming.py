"""Rational certificates for trimming.md. Python 3.10+, standard library."""
from fractions import Fraction as F
from functools import cache
from math import comb
from itertools import product, combinations_with_replacement

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

# Enclose ln x after binary range reduction to [1,2).
def down(x, scale=10**10):
    return F((scale*x)//1, scale)


@cache
def small_log(y):
    assert 1 <= y <= 2
    z = (y-1)/(y+1)
    lo = 2*sum(z**j/j for j in range(1, 27, 2))
    return lo, lo+2*z**27/(27*(1-z*z))


@cache
def logs(x):
    x = F(x)
    assert x > 0
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < F(2)**k:
        k -= 1
    a, b = small_log(x*F(2)**(-k))
    c, d = small_log(F(2))
    return down(a+min(k*c, k*d)), -down(-b-max(k*c, k*d))


L = F('22.18')
m = 2**32
kappa = F('.263')
assert L < 32*logs(2)[0] < 32*logs(2)[1] < F('22.19')
assert logs(31)[1] < F('3.434') and 2*logs(2)[1] < F('1.387')
assert (F('22.19')/F('.14'))**3 < F('.001')*m
assert F('3.434') + F('.14') < L/3
assert L-2*(F('3.434')+F('.14'))-1 > 14
assert L-2*(F('.694')+F('.14'))-1 > 19
assert 2*F('.001')*F('.14')/F('.999') < F('.001')
assert 32*kappa-6 > 1
assert kappa*4*sum(comb(32, j) for j in range(7))/(m//4) < F('.002')
assert logs(19000)[1] < 10
assert 10*(F(3, m//4)+F(2, 2**15)) < F('.001')

# The retained proportion containing a long line, and the cost of bit two.
alpha = F('.482')
assert F(14, 29)-F(1, m) > alpha+F(4, m)
assert F('1.387')/(4*29) < F('.11')**2
assert (F('.11')+(1-alpha)/29)**2 < F('.017')
assert kappa*alpha-F('.017') > F('.109')
assert F('.255')+F('.004')-F('.109') < F('.151')
assert F('.035')+F('.004') < F('.04')
print("Analytic constants, coding errors, two initial bits and rank exceptions passed")


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def certify(d, caps, limit):
    # Subdivide the simplex of residual rank probabilities by longest edges.
    ranks = range(d+1, 7)
    n = len(ranks)
    idx = range(n)
    levels = [[min(i, j)-int(abs(i-j) <= 1)-d for j in ranks] for i in ranks]

    def choose(vertices):
        # Pool consecutive equal or increasing likelihood ratios. This
        # proposes a test vector only. No optimality is required.
        p = [sum(col)/n for col in zip(*vertices)]
        q = [F(0)]*(n+1)
        for i, j in product(idx, repeat=2):
            q[levels[i][j]] += p[i]*p[j]
        pools = []
        for a, b in zip(q[1:], p):
            pools.append((a, b, 1))
            while len(pools) > 1 and pools[-1][0]*pools[-2][1] > pools[-2][0]*pools[-1][1]:
                x, y, k = pools.pop()
                u, v, l = pools.pop()
                pools.append((x+u, y+v, k+l))
        c = [caps[0]]
        for x, y, k in pools:
            for _ in range(k):
                c.append(min(caps[len(c)], max(F('.001'), round(x/y, 3))))
        assert len(c) == n+1 and c == sorted(c, reverse=True)
        assert min(c) >= F('.001') and all(x <= y for x, y in zip(c, caps))
        return c

    def visit(V):
        c = choose(V)
        costs = [kappa*(r-1)+u-1 for r, u in zip(ranks, c[1:])]
        matrix = [[(costs[i]+costs[j])/2-logs(c[levels[i][j]])[0]
                   for j in idx] for i in idx]
        products = [[dot(row, v) for row in matrix] for v in V]
        if all(dot(V[i], products[j]) < limit
               for i, j in combinations_with_replacement(idx, 2)):
            return 1
        _, i, j = max((sum((x-y)**2 for x, y in zip(V[i], V[j])), i, j)
                      for i in idx for j in range(i+1, n))
        midpoint = [(a+b)/2 for a, b in zip(V[i], V[j])]
        return sum(visit(V[:k]+[midpoint]+V[k+1:]) for k in (i, j))

    count = visit([[F(i == j) for j in idx] for i in idx])
    print("Trim through rank", d, "simplex pieces", count, "quadratic charge <", limit)


certify(2, [19, 6, F('3.5'), 3, F('.001')], F('.255'))
certify(3, [14, 4, 3, F('.001')], F('.035'))


# Lower bounds by mass interval. Numbers are in thousandths.
short = [
    0, 0, 0, 0, 2, 5, 7, 9, 11, 14, 16, 17, 19, 21, 23, 24,
    26, 28, 29, 31, 32, 33, 35, 36, 37, 38, 40, 41, 42, 43, 44, 45,
    46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 57, 58, 59, 60,
    61, 61, 62, 63, 64, 65, 65, 66, 67, 67, 68, 69, 69, 70, 71, 71]
above = [
    0, 64, 139, 192, 233, 267, 296, 322, 345, 365, 384, 402, 418, 433, 447, 460,
    473, 485, 496, 507, 517, 527, 537, 546, 555, 563, 571, 579, 587, 594, 602, 609,
    616, 622, 629, 635, 641, 647, 653, 659, 664, 670, 675, 681, 686, 691, 696, 701,
    705, 710, 715, 719, 724, 728, 732, 737, 741, 745, 749, 753, 757, 761, 765, 768]
rest = [
    0, 0, 0, 0, 0, 0, 0, 1, 3, 4, 5, 7, 8, 9, 10, 11,
    12, 13, 15, 16, 17, 18, 19, 19, 20, 21, 22, 23, 24, 25, 26, 26,
    27, 28, 29, 30, 30, 31, 32, 32, 33, 34, 35, 35, 36, 37, 37, 38,
    38, 39, 40, 40, 41, 41, 42, 43, 43, 44, 44, 45, 45, 46, 47, 47]

# At the last depth N >= 10^5. The expression ln(N)^2/N decreases.
assert F('.0001')*(m//4) >= 10**5
assert F('.71')**2 > F('.694')*F('.71') + logs(10**5)[1]**2/10**5


def integrate(size, rates, caps):
    assert rates == sorted(rates) and rates[0] == 0 and len(rates) == 64
    total = 0
    for i, rate in enumerate(rates):
        if not rate:
            continue
        t, rho = F(rate, 1000), F(1)
        z = size*i/64
        for j, c in enumerate(caps):
            assert z*rho >= F('.0001')
            log_mass = logs(z*rho)[0]
            base = L+t-1-logs(c)[1]+2*log_mass
            if j == len(caps)-1:
                assert rho*(base-F('1.42')) > 2*t
            else:
                assert L+log_mass > 0
                nxt = down((rho*base-2*t)/(2*(L+log_mass)))
                assert 0 < 2*nxt < rho
                assert rho*base-2*nxt*(L+log_mass) >= 2*t
                rho = nxt
        total += (2*i+1)*t*(size/64)**2
    print("Starting mass", size, "depth", len(caps)-1, "integral", total)
    return total


s = integrate(F(1), short, [14, 14, 14, 14, 4])
a = integrate(alpha, above, [19, 6, F('3.5')])
b = integrate(F('.517'), rest, [19, 19, 19, 6, F('3.5')])
assert s > F('.05') and a+b > F('.16')
print("Short lines > 0.05, long line > 0.16")
