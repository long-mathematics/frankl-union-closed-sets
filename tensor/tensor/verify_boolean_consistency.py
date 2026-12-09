"""Exact finite checks for boolean_consistency.md; no universal >0.4 claim."""

from fractions import Fraction as Q
from itertools import combinations, product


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
    n = len(matrix)
    for size in range(1, n+1):
        for indices in combinations(range(n), size):
            assert determinant([[matrix[i][j] for j in indices] for i in indices]) >= 0


# The 0.4 pair specification has legal pair tables and full moment PSD,
# but cannot be completed to three jointly defined Boolean signals.
p, pair = Q(2, 5), Q(1, 25)
table = [1-2*p+pair, p-pair, p-pair, pair]
assert table == [Q(6,25), Q(9,25), Q(9,25), Q(1,25)]
assert sum(table) == 1 and min(table) >= 0
moment = [[Q(1)]+[p]*3]
for i in range(3):
    moment.append([p]+[p if i == j else pair for j in range(3)])
assert_psd(moment)
covariance = [[p-p*p if i == j else pair-p*p for j in range(3)] for i in range(3)]
assert_psd(covariance)
assert all(sum(row) == 0 for row in covariance)
assert 1-3*p+3*pair == -Q(2,25)

# Verify the explicit Farkas certificate on all vertices of the cube.
for bits in product((0,1), repeat=3):
    s = sum(bits)
    pair_sum = sum(bits[i]*bits[j] for i in range(3) for j in range(i+1,3))
    assert 1-s+pair_sum == int(s in (0,3))

# Sharp feasible completion at the bound.
sharp = {bits: Q(4,15) if sum(bits) == 1 else Q(1,15) if sum(bits) == 2 else Q(0)
         for bits in product((0,1), repeat=3)}
assert sum(sharp.values()) == 1
for i in range(3):
    assert sum(prob*bits[i] for bits,prob in sharp.items()) == Q(2,5)
for i,j in combinations(range(3),2):
    assert sum(prob*bits[i]*bits[j] for bits,prob in sharp.items()) == Q(1,15)

# Integer cuts, all signed Boolean patterns on scopes up to size six.
integer_checks = 0
for d in range(1,7):
    for bits in product((0,1), repeat=d):
        s = sum(bits)
        for k in range(-1,d+1):
            assert (s-k)*(s-k-1) >= 0
            integer_checks += 1

# All allowed/forbidden patterns for triangle absence outputs.
allowed = {(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,1,1)}
image = set()
for a,b,c in product((0,1), repeat=3):
    u,v,w = a*b,b*c,c*a
    image.add((u,v,w))
    assert u*v == u*w == v*w == u*v*w == a*b*c
assert image == allowed

# Exact local triangle law for independent parent presence probability0.4.
q = Q(3,5)
local = {bits: Q(0) for bits in product((0,1), repeat=3)}
for a,b,c in product((0,1), repeat=3):
    probability = (q if a else 1-q)*(q if b else 1-q)*(q if c else 1-q)
    local[(a*b,b*c,c*a)] += probability
assert local[(1,1,1)] == Q(27,125)
assert local[(0,0,0)] == Q(44,125)
for state in ((1,0,0),(0,1,0),(0,0,1)):
    assert local[state] == Q(18,125)


def union_triangle_moment_check(weights, d):
    """Absence words use bitmask1 for absence; union is bitwise AND."""
    assert sum(weights.values()) == 1 and min(weights.values()) >= 0
    size = 1 << d
    q = [sum(prob for word,prob in weights.items() if word & mask == mask)
         for mask in range(size)]
    actual = [Q(0)]*(1 << (3*d))
    for a,pa in weights.items():
        for b,pb in weights.items():
            for c,pc in weights.items():
                word = (a & b) | ((b & c) << d) | ((c & a) << (2*d))
                actual[word] += pa*pb*pc
    moments = []
    mask = size-1
    for combined in range(1 << (3*d)):
        i = combined & mask
        j = (combined >> d) & mask
        k = (combined >> (2*d)) & mask
        moments.append(q[i|k]*q[i|j]*q[j|k])
    for mask,moment in enumerate(moments):
        assert moment == sum(prob for word,prob in enumerate(actual) if word & mask == mask)
    # Fast Mobius inversion reconstructs all3d-bit atom probabilities.
    reconstructed = moments.copy()
    for bit in range(3*d):
        for mask in range(1 << (3*d)):
            if not (mask >> bit) & 1:
                reconstructed[mask] -= reconstructed[mask | (1 << bit)]
    assert reconstructed == actual
    assert min(reconstructed) >= 0 and sum(reconstructed) == 1
    for word,prob in enumerate(actual):
        if prob:
            for bit in range(d):
                pattern = tuple((word >> (j*d+bit)) & 1 for j in range(3))
                assert pattern in allowed
    return len(moments), len(actual)


# One arbitrary nonuniform law and one uniform non-union-closed layer:
# the moment formula needs independence and characters, not closure.
checks1 = union_triangle_moment_check({x: Q(x+1,36) for x in range(8)},3)
checks2 = union_triangle_moment_check({3:Q(1,3),5:Q(1,3),6:Q(1,3)},3)

# Conditional iid draws within the same fiber: average products correctly.
conditional_q = (Q(1,4),Q(3,4))
conditional_triple = sum(x**3 for x in conditional_q)/2
unconditional_q = sum(conditional_q)/2
assert conditional_triple == Q(7,32)
assert unconditional_q**3 == Q(1,8)
assert conditional_triple != unconditional_q**3

# Pairwise independent parents need not be mutually independent. The XOR
# example has three identical, nonconstant triangle-union outputs.
xor_law = {(a,b,a^b): Q(1,4) for a,b in product((0,1), repeat=2)}
for i,j in combinations(range(3),2):
    for x,y in product((0,1), repeat=2):
        assert sum(prob for word,prob in xor_law.items()
                   if word[i] == x and word[j] == y) == Q(1,4)
for (a,b,c),prob in xor_law.items():
    assert (a|b) == (b|c) == (c|a)
assert sum(prob for (a,b,c),prob in xor_law.items() if a|b) == Q(3,4)

# Verify the exact entropy coefficient identity underlying monogamy,
# before imposing determinism and the independent-source Markov equalities.
def entropy_form(*variables):
    key = frozenset(variables)
    return {} if not key else {key: 1}

def linear_sum(*terms):
    out = {}
    for coefficient,form in terms:
        for key,value in form.items():
            out[key] = out.get(key,0)+coefficient*value
    return {key:value for key,value in out.items() if value}

def cmi(x,y,z=()):
    return linear_sum((1,entropy_form(*(set(x)|set(z)))),
                      (1,entropy_form(*(set(y)|set(z)))),
                      (-1,entropy_form(*z)),
                      (-1,entropy_form(*(set(x)|set(y)|set(z)))))

identity = linear_sum(
    (1,entropy_form('U')),
    (-1,cmi('U','V')),(-1,cmi('U','W')),(-1,cmi('A','B','U')),
    (-1,entropy_form('U','A','B')),(1,entropy_form('A','B')),
    (1,cmi('A','B')),
    (-1,cmi('U','B','V')),(1,cmi('U','V','B')),
    (-1,cmi('U','A','W')),(1,cmi('U','W','A')))
assert identity == {}

print('PASS: exact Boolean and triangle consistency checks.')
print('PSD pair specification forces negative atom sum:', -Q(2,25))
print('Sharp corrected pair intersection at p=.4:', Q(1,15))
print('Integer vertex checks:', integer_checks)
print('Full triangle moments / reconstructed atoms per law:', checks1, checks2)
print('Conditional average triple:', conditional_triple,
      '; incorrect product of averages:', unconditional_q**3)
print('Exact monogamy entropy identity and XOR source-dependence example: PASS')
print('No exclusion of the published witness or universal>.4 theorem is claimed.')
