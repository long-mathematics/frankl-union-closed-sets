"""Exact checks for the latent-pool coupling and weighted covariance extension.

This script uses only Python's standard library and rational arithmetic.
It does not establish a universal union-closed bound above 0.4. It verifies
the finite model and exact inequalities in latent_pool_coupling.md.
"""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import comb


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def log_unit_interval(x, terms=45):
    """Exact enclosure of log(x), for 1<=x<=2, via 2 atanh((x-1)/(x+1))."""
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    lower = 2*sum(z**(2*j+1)/(2*j+1) for j in range(terms))
    tail = 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    return lower, lower+tail


LOG2 = log_unit_interval(Q(2))


@lru_cache(maxsize=None)
def log_interval(x, terms=45):
    x = Q(x)
    assert x > 0
    exponent = 0
    while x >= 2:
        x /= 2
        exponent += 1
    while x < 1:
        x *= 2
        exponent -= 1
    lo, hi = log_unit_interval(x, terms=terms)
    if exponent >= 0:
        return lo+exponent*LOG2[0], hi+exponent*LOG2[1]
    return lo+exponent*LOG2[1], hi+exponent*LOG2[0]


@lru_cache(maxsize=None)
def entropy_interval(p, terms=45):
    if p in (0, 1):
        return Q(0), Q(0)
    plo, phi = log_interval(p, terms)
    qlo, qhi = log_interval(1-p, terms)
    return -p*phi-(1-p)*qhi, -p*plo-(1-p)*qlo


def falling(x, j):
    value = 1
    for i in range(j):
        value *= x-i
    return value


def latent_prefix(n, r, k, left, right):
    """Joint prefix mass and next-bit joint probability for fixed bit histories."""
    ell = len(left)
    assert ell == len(right) and ell < n
    a, b = sum(left), sum(right)
    c = sum(x*y for x, y in zip(left, right))
    return latent_counts(n, r, k, ell, a, b, c)


def latent_counts(n, r, k, ell, a, b, c):
    """Same formula on the sufficient occupancy state (ell,a,b,c)."""
    union = a+b-c
    m, alpha, beta = n-ell, r-a, r-b
    weights = []
    for z in range(ell-union+1):
        t = k-union-z
        weight = choose(ell-union, z)*choose(m, t)*choose(t, alpha)*choose(t, beta)
        if weight:
            weights.append((t, weight))
    total = sum(weight for t, weight in weights)
    mass = Q(total, choose(n, k)*choose(k, r)**2)
    if total == 0:
        return Q(0), Q(0)
    joint_bit = Q(0) if alpha*beta == 0 else (
        Q(alpha*beta, m)*sum(Q(weight, t) for t, weight in weights)/total)
    return mass, joint_bit


def determinant(matrix):
    rows = [[Q(x) for x in row] for row in matrix]
    answer = Q(1)
    for column in range(len(rows)):
        pivot = next((i for i in range(column, len(rows)) if rows[i][column]), None)
        if pivot is None:
            return Q(0)
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            answer = -answer
        diagonal = rows[column][column]
        answer *= diagonal
        for i in range(column+1, len(rows)):
            factor = rows[i][column]/diagonal
            for j in range(column+1, len(rows)):
                rows[i][j] -= factor*rows[column][j]
    return answer


def assert_psd(matrix):
    assert all(matrix[i][j] == matrix[j][i] for i in range(len(matrix))
               for j in range(len(matrix)))
    for size in range(1, len(matrix)+1):
        for indices in combinations(range(len(matrix)), size):
            assert determinant([[matrix[i][j] for j in indices] for i in indices]) >= 0


# Exact reserve target at p=0.4: delta=(7-3 sqrt(5))/10.
delta_lo = Q('0.02917960675006309107')
delta_hi = Q('0.02917960675006309109')
sqrt_upper = (7-10*delta_lo)/3
sqrt_lower = (7-10*delta_hi)/3
assert 0 < sqrt_lower < sqrt_upper
assert sqrt_lower**2 < 5 < sqrt_upper**2

# Model with all marginals exactly 0.4 and global maximal correlation 0.5.
n, r, k = 35, 14, 20
rho = Q(r*(n-k), k*(n-r))
assert rho == Q(1, 2)
eigenvalues = [Q(falling(r, j)*falling(n-k, j),
                 falling(k, j)*falling(n-r, j)) for j in range(r+1)]
assert eigenvalues[0] == 1
assert all(0 <= value <= rho for value in eigenvalues[1:])

# Hypergeometric intersection law; exchangeability gives entropy of full union.
union_lo = union_hi = Q(0)
total_probability = Q(0)
for intersection in range(max(0, 2*r-k), r+1):
    probability = Q(choose(r, intersection)*choose(k-r, r-intersection), choose(k, r))
    total_probability += probability
    size = 2*r-intersection
    count_lo, count_hi = log_interval(choose(n, size))
    prob_lo, prob_hi = log_interval(probability)
    union_lo += probability*(count_lo-prob_hi)
    union_hi += probability*(count_hi-prob_lo)
assert total_probability == 1
input_lo, input_hi = log_interval(choose(n, r))
gain_lo, gain_hi = union_lo-input_hi, union_hi-input_lo
assert Q('1.97989528050634344') < gain_lo
assert gain_hi < Q('1.97989528050634345')

# Exact occupancy-state sum of the ordinary sequential output floor.
# This is <= H(A union B), but already exceeds input entropy by >0.8117.
# Eight atanh terms suffice for a rigorous lower bound; range-reduced log(2)
# still uses the higher-precision interval above.
sequential_lo = sequential_hi = Q(0)
positive_states = 0
for ell in range(n):
    m = n-ell
    stage_mass = Q(0)
    for a in range(max(0, r-m), min(r, ell)+1):
        for b in range(max(0, r-m), min(r, ell)+1):
            for c in range(max(0, a+b-ell), min(a, b)+1):
                mass, joint_bit = latent_counts(n, r, k, ell, a, b, c)
                if not mass:
                    continue
                prefix_count = choose(ell, c)*choose(ell-c, a-c)*choose(ell-a, b-c)
                state_mass = prefix_count*mass
                stage_mass += state_mass
                union_bit = Q(2*r-a-b, m)-joint_bit
                assert 0 <= union_bit <= 1
                lo, hi = entropy_interval(union_bit, terms=8)
                # Outward rounding keeps a common denominator in the sum;
                # every inequality remains rigorous rational arithmetic.
                scale = 10**12
                rounded_lo = Q((lo*scale).__floor__(), scale)
                rounded_hi = Q((hi*scale).__ceil__(), scale)
                sequential_lo += state_mass*rounded_lo
                sequential_hi += state_mass*rounded_hi
                positive_states += 1
    assert stage_mass == 1
sequential_gain_lo = sequential_lo-input_hi
sequential_gain_hi = sequential_hi-input_lo
assert sequential_gain_lo > Q('0.8117185')
assert sequential_gain_hi < Q('0.8117186')

# Transition kernels require overlap information, and the unweighted
# covariance matrix need not be positive semidefinite.
states = list(product((0, 1), repeat=2))
mu = [Q(choose(n-2, r-sum(state)), choose(n, r)) for state in states]
rates = [Q(r-sum(state), n-2) for state in states]
J, C = [], []
for i, left in enumerate(states):
    joint_row, covariance_row = [], []
    for j, right in enumerate(states):
        mass, joint_bit = latent_prefix(n, r, k, left, right)
        joint_row.append(mass)
        covariance_row.append(joint_bit-rates[i]*rates[j])
    J.append(joint_row)
    C.append(covariance_row)
assert all(sum(row) == marginal for row, marginal in zip(J, mu))
first, second = states.index((1, 0)), states.index((0, 1))
assert rates[first] == rates[second] == Q(13, 33)
d, o = C[first][first], C[first][second]
assert d == Q(13520, 116523) and o == Q(845, 6534)
assert d-o == -Q(845, 63558)
assert o/(rates[first]*(1-rates[first])) == Q(13, 24) > Q(53, 100)
assert determinant([[d, o], [o, d]]) < 0

weighted = [[J[i][j]*C[i][j] for j in range(4)] for i in range(4)]
upper_difference = [[(rho*mu[i]*rates[i]*(1-rates[i]) if i == j else Q(0))
                     -weighted[i][j] for j in range(4)] for i in range(4)]
assert_psd(weighted)
assert_psd(upper_difference)

# Explicit asymptotic entropy lower bound at n=350, r=140, k=200.
large_n, large_k = 350, 200
h52lo, h52hi = entropy_interval(Q(13, 25))
h40lo, h40hi = entropy_interval(Q(2, 5))
lognlo, lognhi = log_interval(large_n+1)
large_gain_lower = large_n*(h52lo-h40hi)-lognhi-Q(3*large_n, 100*(large_k-1))
assert large_gain_lower > Q(85, 100)

# Same-model separations at p=0.4 and p=0.42. The analytic conditioning
# bound on total correlation proves that the ordinary sequential floor
# increases entropy, while all independent unions decrease it.
separations = []
for size, rank, pool, target_gain in [(1400, 560, 800, Q('6.45')),
                                     (3550, 1491, 2100, Q('9.74'))]:
    p, t = Q(rank, size), Q(pool, size)
    assert Q(rank*(size-pool), pool*(size-rank)) == Q(1, 2)
    q = 2*p-p*p/t
    hp_lo, hp_hi = entropy_interval(p)
    hq_lo, hq_hi = entropy_interval(q)
    log_size_hi = log_interval(size+1)[1]
    log_pool_hi = log_interval(pool+1)[1]
    seq_lower = size*(hq_lo-hp_hi)-log_size_hi-2*log_pool_hi
    assert seq_lower > target_gain
    independent_q = (1-p)**2
    assert independent_q < Q(1, 2)
    hind_hi = entropy_interval(independent_q)[1]
    independent_gap = size*(hp_lo-hind_hi)-log_size_hi
    assert independent_gap > 0
    separations.append((size, p, q, seq_lower, independent_gap))

# Independent unions of ANY number of parents pass the whole-input entropy
# budget on the uniform 400-layer of [1000]. These elementary checks imply
# H(input)-H(union of t iid copies)>9 for every integer t>=2.
assert Q(27, 10)**7 > 1001
assert sum(Q(1, __import__('math').factorial(j)) for j in range(5)) > Q(27, 10)
assert 1000*Q(2, 125)-7 == 9

print('PASS: latent-pool entropy and exact weighted covariance checks.')
print('Reserve target at 0.4 lies in:', float(delta_lo), float(delta_hi))
print('Global maximal correlation:', rho)
print('n=35 entropy gain enclosure:', float(gain_lo), float(gain_hi))
print('Ordinary sequential entropy floor gain:',
      float(sequential_gain_lo), float(sequential_gain_hi))
print('Occupancy states checked with exact mass normalization:', positive_states)
print('Non-Gram local eigenvalue d-o:', d-o)
print('Local normalized off-diagonal covariance:', Q(13, 24), '> 0.53')
print('Both weighted covariance PSD inequalities verified by all principal minors.')
print('n=350 analytic entropy gain lower bound:', float(large_gain_lower))
for size, p, q, gain, independent_gap in separations:
    print('Same-model separation:', 'n=', size, 'p=', p, 'union rate=', q,
          'sequential gain >', float(gain), 'independent loss >', float(independent_gap))
print('This is a model mechanism, NOT a universal union-closed >0.4 theorem.')
