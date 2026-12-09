"""Exact finite checks for tensor additivity and marked moment consistency.

All arithmetic is rational. The general additivity and copositivity theorems
are proved in tensor_consistency.md; these checks audit their finite witnesses.
"""

from fractions import Fraction as Q
from itertools import product


def transpose(a):
    return [list(row) for row in zip(*a)]


def matmul(a, b):
    return [[sum(x*y for x, y in zip(row, column)) for column in zip(*b)]
            for row in a]


def assert_psd(a):
    """Exact symmetric Schur elimination, including zero pivots."""
    n = len(a)
    assert all(a[i][j] == a[j][i] for i in range(n) for j in range(n))
    a = [[Q(v) for v in row] for row in a]
    for k in range(n):
        pivot = a[k][k]
        assert pivot >= 0
        if pivot == 0:
            assert all(a[k][j] == 0 for j in range(k+1, n))
            continue
        for i in range(k+1, n):
            for j in range(k+1, n):
                a[i][j] -= a[i][k]*a[k][j]/pivot


def covariance(joint, marginal):
    return [[joint[i][j]-marginal[i]*marginal[j]
             for j in range(len(marginal))] for i in range(len(marginal))]


def assert_controlled(joint, marginal, rho):
    n = len(marginal)
    assert all(value >= 0 for row in joint for value in row)
    assert all(sum(row) == marginal[i] for i, row in enumerate(joint))
    cov = covariance(joint, marginal)
    variance = [[(marginal[i] if i == j else 0)-marginal[i]*marginal[j]
                 for j in range(n)] for i in range(n)]
    upper = [[rho*variance[i][j]-cov[i][j] for j in range(n)] for i in range(n)]
    assert_psd(cov)
    assert_psd(upper)


def cycle_edge(i, j):
    return (i-j) % 5 in (1, 4)


horn = [[Q(-1 if cycle_edge(i, j) else 1) for j in range(5)] for i in range(5)]
joint = [[Q(31 if i == j else 19 if cycle_edge(i, j) else 3, 375)
          for j in range(5)] for i in range(5)]
mu = [Q(1, 5)]*5
rho = Q(53, 100)
assert_controlled(joint, mu, rho)
horn_pairing = sum(horn[i][j]*joint[i][j] for i in range(5) for j in range(5))
assert horn_pairing == -Q(1, 75)

# Horn copositivity is proved by mass merging on the triangle-free cycle.
# Check the finite graph premise: maximum clique size is two.
for bits in product((0, 1), repeat=5):
    support = [i for i, bit in enumerate(bits) if bit]
    if all(cycle_edge(i, j) for i in support for j in support if i != j):
        assert len(support) <= 2

# The exact nonconstant eigenvalues are (20 +/- 8 sqrt(5))/75.
assert 20**2 > 8**2*5
sqrt_upper = (75*rho-20)/8
assert sqrt_upper > 0 and sqrt_upper**2 > 5

# Independent tensoring preserves the same correlation cap, not its square.
tensor_joint = [[joint[i][j]*joint[k][ell]
                 for j in range(5) for ell in range(5)]
                for i in range(5) for k in range(5)]
assert_controlled(tensor_joint, [Q(1, 25)]*25, rho)

# Convert the impossible common-latent simplex moments into five candidate
# absence-rate variables Q_i=(1+v_i)/2, all with mean 0.6.
rate_moments = [[Q(7, 20)+joint[i][j]/4 for j in range(5)] for i in range(5)]
rate_means = [Q(3, 5)]*5
rate_cov = [[rate_moments[i][j]-rate_means[i]*rate_means[j]
             for j in range(5)] for i in range(5)]
assert_psd(rate_cov)
assert all(rate_cov[i][i] <= Q(1, 25) for i in range(5))
rate_pairing = sum(horn[i][j]*rate_moments[i][j] for i in range(5) for j in range(5))
assert rate_pairing == Q(7, 4)-Q(1, 300)

# Three Boolean signals: PSD and entrywise-positive literal moments still
# need not admit any common atomic law. These numbers are the shared
# three-signal obstruction developed in the companion analysis.
means = [Q(2, 5)]*3
augmented = [[Q(1)]+means]
for i in range(3):
    augmented.append([means[i]]+[means[i] if i == j else Q(1, 25) for j in range(3)])
literal_map = [[Q(1), Q(0), Q(0), Q(0)]]
for i in range(3):
    positive = [Q(0)]*4
    positive[i+1] = 1
    negative = [Q(1)] + [Q(0)]*3
    negative[i+1] = -1
    literal_map.extend([negative, positive])
literal_moments = matmul(matmul(literal_map, augmented), transpose(literal_map))
assert_psd(literal_moments)
assert all(value >= 0 for row in literal_moments for value in row)
for i in range(3):
    lo, hi = 2*i+1, 2*i+2
    assert literal_moments[lo][hi] == 0
    assert all(literal_moments[lo][j]+literal_moments[hi][j] == literal_moments[0][j]
               for j in range(7))
for bits in product((0, 1), repeat=3):
    count = sum(bits)
    assert (count-1)*(count-2) >= 0
boolean_cut = 1-sum(means)+3*Q(1, 25)
assert boolean_cut == -Q(2, 25)

# Audit the specific uniform lifting construction in source Section 7.
# The visible full two-bit cube has product-Bernoulli(0.4) probabilities.
visible_multiplicities = {0: 9, 1: 6, 2: 6, 3: 4}
total = sum(visible_multiplicities.values())
blocks = {}
next_position = 2
for atom, multiplicity in visible_multiplicities.items():
    blocks[atom] = list(range(next_position, next_position+multiplicity-1))
    next_position += multiplicity-1
lifted = []
for visible, multiplicity in visible_multiplicities.items():
    for own_prefix in range(multiplicity):
        lifted_word = visible
        for atom, positions in blocks.items():
            used = own_prefix if visible == atom else len(positions) if visible & ~atom else 0
            for position in positions[:used]:
                lifted_word |= 1 << position
        lifted.append(lifted_word)
lifted_support = set(lifted)
assert len(lifted_support) == total == 25
assert all((a | b) in lifted_support for a in lifted for b in lifted)
assert all(Q(sum((word >> i) & 1 for word in lifted), total) == Q(2, 5)
           for i in range(2))
for atom, positions in blocks.items():
    proper_mass = Q(sum(weight for visible, weight in visible_multiplicities.items()
                        if visible != atom and not (visible & ~atom)), total)
    for j, position in enumerate(positions, start=1):
        frequency = Q(sum((word >> position) & 1 for word in lifted), total)
        assert frequency == 1-proper_mass-Q(j, total)
assert Q(sum((word >> blocks[0][0]) & 1 for word in lifted), total) == Q(24, 25)

print('PASS: exact tensor-control and marked-moment checks.')
print('Five-history law passes global correlation control rho=0.53.')
print('Horn pairing =', horn_pairing, ': law is not completely positive.')
print('25-history product law passes the same rho=0.53 cap.')
print('Five candidate absence means are all 0.6; covariance is PSD.')
print('Their common-latent Horn cut fails by', Q(1, 300), 'in the rate moment form.')
print('Three-signal literal matrix is PSD and entrywise nonnegative;')
print('the exact Boolean atomic cut is violated by', -boolean_cut, '.')
print('Specific uniform lift: 25 sets, all 625 pairwise unions verified;')
print('both visible frequencies=0.4, but a private-bit frequency=24/25.')
print('No universal union-closed frequency improvement is asserted.')
