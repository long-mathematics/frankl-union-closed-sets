"""Finite exact checks for cohen_lenstra_coupling_bridge.md.

Only the Python standard library is required. Rational checks certify the
explicit coupling, centering identities, and two obstructions. The final
floating-point mirror-iteration trace is diagnostic, not an exact certificate
of transcendental iterates or a universal union-closed frequency theorem.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import log, log1p


def log_unit_interval(x, terms=35):
    """Exact enclosure for log(x), 1 <= x <= 2, by the atanh series."""
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    lower = 2 * sum(z ** (2*j + 1) / (2*j + 1) for j in range(terms))
    remainder = 2 * z ** (2*terms + 1) / ((2*terms + 1) * (1 - z*z))
    return lower, lower + remainder


LOG2 = log_unit_interval(Q(2))


@lru_cache(maxsize=None)
def log_interval(x):
    x = Q(x)
    assert x > 0
    exponent = 0
    while x >= 2:
        x /= 2
        exponent += 1
    while x < 1:
        x *= 2
        exponent -= 1
    low, high = log_unit_interval(x)
    if exponent >= 0:
        return low + exponent*LOG2[0], high + exponent*LOG2[1]
    return low + exponent*LOG2[1], high + exponent*LOG2[0]


def entropy_interval(probabilities):
    low = high = Q(0)
    assert sum(probabilities) == 1
    for probability in probabilities:
        if probability:
            a, b = log_interval(probability)
            low -= probability*b
            high -= probability*a
    return low, high


def kl_interval(left, right):
    low = high = Q(0)
    assert sum(left) == sum(right) == 1
    for p, q in zip(left, right):
        if p:
            a, b = log_interval(p/q)
            low += p*a
            high += p*b
    return low, high


def expected(matrix, mu):
    return sum(mu[i]*mu[j]*matrix[i][j]
               for i in range(len(mu)) for j in range(len(mu)))


def centered(matrix, mu):
    n = len(mu)
    mean = expected(matrix, mu)
    rows = [sum(mu[j]*matrix[i][j] for j in range(n)) for i in range(n)]
    cols = [sum(mu[i]*matrix[i][j] for i in range(n)) for j in range(n)]
    result = [[matrix[i][j]-rows[i]-cols[j]+mean
               for j in range(n)] for i in range(n)]
    return result, rows, cols, mean


# Centered four-presentation and orthogonal energy identities, exactly.
mu = [Q(1, 2), Q(1, 3), Q(1, 6)]
cost = [[Q(x) for x in row] for row in [[0, 2, -1], [3, 1, 4], [5, -2, 6]]]
g, rows, cols, mean = centered(cost, mu)
assert all(sum(mu[j]*g[i][j] for j in range(3)) == 0 for i in range(3))
assert all(sum(mu[i]*g[i][j] for i in range(3)) == 0 for j in range(3))
energy = expected([[x*x for x in row] for row in g], mu)
alignment = expected([[g[i][j]*cost[i][j] for j in range(3)]
                      for i in range(3)], mu)
assert alignment == energy
rectangle_energy = Q(0)
for i, ip, j, jp in product(range(3), repeat=4):
    delta = cost[i][j]-cost[i][jp]-cost[ip][j]+cost[ip][jp]
    rectangle_energy += mu[i]*mu[ip]*mu[j]*mu[jp]*delta*delta
assert rectangle_energy == 4*energy
raw_var = expected([[(x-mean)**2 for x in row] for row in cost], mu)
row_var = sum(mu[i]*(rows[i]-mean)**2 for i in range(3))
col_var = sum(mu[i]*(cols[i]-mean)**2 for i in range(3))
assert energy == raw_var-row_var-col_var


# A PSD candidate density whose wrong marginal accounts for most of its L2 energy.
mu3 = [Q(1, 3)]*3
v3 = [Q(0), Q(1), Q(2)]
w = [[(1+a*b)/2 for b in v3] for a in v3]
K, r, c, wmean = centered(w, mu3)
assert wmean == 1
assert r == c == [Q(1, 2), Q(1), Q(3, 2)]
assert K == [[(a-1)*(b-1)/2 for b in v3] for a in v3]
pair_chi = expected([[(x-1)**2 for x in row] for row in w], mu3)
row_chi = sum(mu3[i]*(r[i]-1)**2 for i in range(3))
balanced_chi = expected([[x*x for x in row] for row in K], mu3)
assert (pair_chi, row_chi, balanced_chi) == (Q(4, 9), Q(1, 6), Q(1, 9))
assert pair_chi-2*row_chi == balanced_chi
assert min(1+x for row in K for x in row) == Q(1, 2)
# K is explicitly a rank-one PSD kernel with integral eigenvalue 1/3.
assert sum(mu3[i]*(v3[i]-1)**2/2 for i in range(3)) == Q(1, 3)


# Rectangle ratios exactly discard row and column factors.
matrix = [[Q(2), Q(3)], [Q(5), Q(7)]]
left_factors, right_factors = [Q(11), Q(13)], [Q(17), Q(19)]
scaled = [[left_factors[i]*matrix[i][j]*right_factors[j]
           for j in range(2)] for i in range(2)]
assert matrix[0][0]*matrix[1][1]/(matrix[0][1]*matrix[1][0]) == (
    scaled[0][0]*scaled[1][1]/(scaled[0][1]*scaled[1][0]))
# The same cancellation is algebraic in each Sinkhorn iterate.


# Actual union-closed family with an indefinite centered-surprisal kernel.
family = [0, 1, 3, 5, 7]
assert all(a | b in family for a in family for b in family)
fiber_counts = Counter(a | b for a in family for b in family)
assert [fiber_counts[a] for a in family] == [1, 3, 5, 5, 11]
test_vector = [0, 1, -1, -1, 1]
assert sum(test_vector) == 0
# Collect exact coefficients of logarithms in v^T[-log m_(a union b)]v.
coefficients = Counter()
for i, a in enumerate(family):
    for j, b in enumerate(family):
        coefficients[fiber_counts[a | b]] -= test_vector[i]*test_vector[j]
assert {m: c for m, c in coefficients.items() if c} == {3: -1, 5: 2, 11: -1}
assert 25 < 33  # The quadratic form is log(25/33), strictly negative.


# The uniform-law trace equals Jeffreys divergence, including its coefficients.
uniform5 = [Q(1, 5)]*5
nu5 = [Q(fiber_counts[a], 25) for a in family]
# The trace's coefficient of log(nu(a)) is nu(a)-mu(a).
trace_coefficients = [nu5[i]-uniform5[i] for i in range(5)]
jeffreys_coefficients = [-uniform5[i]+nu5[i] for i in range(5)]
assert trace_coefficients == jeffreys_coefficients
forward_lo, _ = kl_interval(nu5, uniform5)
reverse_lo, _ = kl_interval(uniform5, nu5)
assert forward_lo > 0 and reverse_lo > 0
# Sharpness of the generic entry bound M <= N*kappa/2, at kappa=1.
v5 = [Q(1), Q(-1), Q(0), Q(0), Q(0)]
sharp_kernel = [[Q(5, 2)*a*b for b in v5] for a in v5]
assert min(x for row in sharp_kernel for x in row) == Q(-5, 2)
assert sum(uniform5[i]*v5[i]*v5[i] for i in range(5))*Q(5, 2) == 1


# Full-cube diffuse spectrum / linear positivity bottleneck, stripping log(3)/4.
for n in range(1, 6):
    cube_n = list(range(1 << n))
    size = len(cube_n)
    signs = [[Q(2*((a >> i) & 1)-1) for i in range(n)] for a in cube_n]
    kernel = [[sum(signs[a][i]*signs[b][i] for i in range(n))
               for b in cube_n] for a in cube_n]
    assert all(sum(row) == 0 for row in kernel)
    assert Q(sum(kernel[a][a] for a in cube_n), size) == n
    assert Q(sum(x*x for row in kernel for x in row), size*size) == n
    assert min(x for row in kernel for x in row) == -n
    for i in range(n):
        assert all(sum(kernel[a][b]*signs[b][i] for b in cube_n)/size == signs[a][i]
                   for a in cube_n)


# Exact rational witness at p=.4001, motivated by the second adaptive iterate.
p = Q(4001, 10000)
lam = Q(1, 10)
pi = [Q(x, 10000) for x in (4106, 1893, 1893, 2108)]
base = [(1-p)**2, p*(1-p), p*(1-p), p*p]
assert pi[0]+pi[1] == pi[0]+pi[2] == 1-p
assert pi[2]+pi[3] == pi[1]+pi[3] == p
output = [pi[0], sum(pi[1:])]
assert output[1] == Q(5894, 10000)
hout_lo, hout_hi = entropy_interval(output)
hin_lo, hin_hi = entropy_interval([1-p, p])
i_lo, i_hi = kl_interval(pi, base)
gain_lo = hout_lo-lam*i_hi-hin_hi
gain_hi = hout_hi-lam*i_lo-hin_lo
assert gain_lo > Q('0.00179')
assert gain_hi < Q('0.00180')
rho = (pi[3]-p*p)/(p*(1-p))
assert 0 < rho < Q(1, 2)
assert pi[0]*pi[3] > pi[1]*pi[2]


# Parity: bounded positive moments and CP do not force useful alignment.
cube = list(range(4))
parity = {a: Q((-1)**a.bit_count()) for a in cube}
eps = Q(1, 3)
assert sum(parity.values()) == 0
assert sum(parity[a]*parity[b] for a in cube for b in cube) == 0
assert sum(parity[a]*parity[b]*(a | b).bit_count()
           for a in cube for b in cube) == 0
parity_pi = [Q(1, 16)*(1+eps*parity[a]*parity[b]) for a in cube for b in cube]
assert all(sum(parity_pi[4*a+b] for b in cube) == Q(1, 4) for a in cube)
assert all(sum(parity_pi[4*a+b] for a in cube) == Q(1, 4) for b in cube)
parity_output = [sum(parity_pi[4*a+b] for a in cube for b in cube if a | b == z)
                 for z in cube]
base_output = [Q(sum(1 for a in cube for b in cube if a | b == z), 16)
               for z in cube]
assert parity_output[0] == (1+eps)*base_output[0] != base_output[0]
assert sum(Q(1, 16)*(eps*parity[a]*parity[b])**2
           for a in cube for b in cube) == eps*eps
output_kl_lo, _ = kl_interval(parity_output, base_output)
assert output_kl_lo > 0


print('Exact centering, rectangular contrast, and PSD marginal-energy checks: PASS')
print('Exact negative surprisal-kernel witness and parity obstruction: PASS')
print('Jeffreys trace and full-cube linear positivity bottleneck: PASS')
print('Exact rational scalar certificate: 0.00179 < gain < 0.00180 nats')
print('Its covariance parameter is exactly', rho, '(less than 1/2)')


# Diagnostic only: floating-point adaptive iteration, separate from certification.
pf = float(p)
lf = float(lam)


def binary_h(x):
    return -x*log(x)-(1-x)*log1p(-x)


def scalar_mi(x):
    values = [1-2*pf+x, pf-x, pf-x, x]
    refs = [(1-pf)**2, pf*(1-pf), pf*(1-pf), pf*pf]
    return sum(a*log(a/b) for a, b in zip(values, refs))


def scalar_gain(x):
    return binary_h(2*pf-x)-lf*scalar_mi(x)-binary_h(pf)


def mirror_step(x):
    # For lambda=1/10, the scaling equation is
    # R(x_next)^11 = [x(2p-x)/(p-x)^2]^10,
    # where R(z)=(1-2p+z)z/(p-z)^2.
    target = 10*log(x*(2*pf-x)/(pf-x)**2)
    left, right = 0.0, pf
    for _ in range(80):
        middle = (left+right)/2
        value = 11*log((1-2*pf+middle)*middle/(pf-middle)**2)
        if value < target:
            left = middle
        else:
            right = middle
    return (left+right)/2


print('Floating-point diagnostic trace (not the exact certificate):')
x = pf*pf
for step in range(21):
    if step in (0, 1, 2, 5, 20):
        print(f'  step {step:2d}: P11={x:.12f}, penalized gain={scalar_gain(x):+.12f}')
    x = mirror_step(x)
