"""Exact new arithmetic for a paper-level refinement to p=0.38509156.

Standard library only. The adjoining JSON file contains verbatim packed-table
lines extracted from the author's pinned Lean certificate. This script decodes
those lines, checks all new affine majorants and rational scalar inequalities.
It assumes the author's published certificate and its formal soundness theorems;
it is not a replay or a Lean formalization of the original certificate.
"""

from fractions import Fraction as Q
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / 'stage_price_source_extracts.json').read_text())
assert DATA['repository'] == 'Asaka-Astronage/frankl-3850905'
assert DATA['commit'] == '67375c795007517d947ea4bf97e092bfc8dc4fb9'


def unpack(line):
    """Decode Clock0905.WideVector's 141+92 radix-2^128 entries exactly."""
    blocks = re.findall(r'⟨(0x[0-9a-fA-F]+),(\d+),(\d+)⟩', line)
    assert len(blocks) == 2
    values = []
    for (raw, bias, bound), size in zip(blocks, (141, 92)):
        packed, bias, bound = int(raw, 16), int(bias), int(bound)
        for i in range(141):
            value = ((packed >> (128*i)) % (1 << 128)) - bias
            assert abs(value) <= bound
            if i < size:
                values.append(value)
        # The second packed block has padding to 141 entries; only its
        # first 92 entries belong to the 233-node vector.
        assert packed >> (128*141) == 0
    return values


grid = unpack(DATA['locations']['line'])
assert grid[0] == 0 and grid[-1] == 10**8
assert all(x < y for x, y in zip(grid, grid[1:]))
assert [row['stage'] for row in DATA['columns']] == list(range(123))
prices = [unpack(row['loc0']) for row in DATA['columns']]
assert all(u >= 0 for row in prices for u in row)
assert max(max(row) for row in prices) == 182040593309
middle_entropy_test = unpack(DATA['middle_entropy_upper_test']['line'])

P0 = Q(770181, 2000000)
P = Q(9627289, 25000000)  # 0.38509156
S = 1 - P
ETA = P - P0


def upper_concave_hull(values):
    hull = []
    for k in range(len(grid)):
        while len(hull) >= 2:
            i, j = hull[-2:]
            if ((values[j]-values[i]) * (grid[k]-grid[j]) <=
                    (values[k]-values[j]) * (grid[j]-grid[i])):
                hull.pop()
            else:
                break
        hull.append(k)
    return hull


high_bounds = []
for values in prices[:122]:
    hull = upper_concave_hull(values)
    left, right = next((i, j) for i, j in zip(hull, hull[1:])
                       if grid[i] <= S*10**8 <= grid[j])
    slope = Q(values[right]-values[left], grid[right]-grid[left])
    intercept = values[left] - slope*grid[left]
    # A decreasing affine majorant gives E u <= intercept+slope*(10^8 S)
    # for every rounded posterior law with E q >= S.
    assert slope <= 0
    assert all(u <= intercept+slope*x for x, u in zip(grid, values))
    high_bounds.append(intercept+slope*S*10**8)

HIGH_PRICE_BOUND = Q(110026000000)
assert sum(high_bounds) / 122 < HIGH_PRICE_BOUND

# field1_3 / 10^12 <= L(q)-0.38, whose expectation is nonpositive
# for every middle-coordinate rounded posterior law. This is already an
# input constraint of the original certificate.
MIDDLE_PRICE_BOUND = Q(73100000000)
ENTROPY_MULTIPLIER = Q(181000000000)
assert all(Q(u) <= MIDDLE_PRICE_BOUND + ENTROPY_MULTIPLIER*Q(f, 10**12)
           for u, f in zip(prices[122], middle_entropy_test))

# The scalar prices and floors below are published certificate inputs.
A = 90002082342
B = 9997917658
D = 8530124712
F = 10260782439
G = 425478465
HIGH_FLOOR = Q(14658525, 122)
MIDDLE_FLOOR = Q(120712)
lam = Q(790000)
Anew = A + lam

a = Q(23, 200)
b = Q(37, 100)
M = Q(203, 100)
C = Q(123, 50)
w = Q(9, 100)
t1 = Q(159764857, 50000000)
t53 = Q(10000, 1827)
r1 = Q(1272553, 1000000)
r53 = Q(367317, 250000)
L1 = (a/r1+b) ** -2
L53 = (a/r53+b) ** -2

assert S > C*w
low_margins = []
for rho, t, r in [(Q(1), t1, r1), (Q(53, 100), t53, r53)]:
    assert 0 < t*M*w <= 1
    margin = 1 + 2*t*(S-C*w)/M - t*t*rho/(4*M*M) - r*r
    assert margin > 0
    low_margins.append((rho, margin))

assert F > D
assert B*L53+D*L1 < Anew < B*L53+F*L1

phi_lower = Q(1618033, 1000000)
assert phi_lower > 1 and phi_lower*phi_lower-phi_lower-1 < 0
log2_upper = Q(347, 500)
z, terms = Q(1, 3), 5
log2_series_upper = 2*sum(z**(2*k+1)/(2*k+1) for k in range(terms))
log2_series_upper += 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
assert log2_series_upper < log2_upper
delta = 1-phi_lower*S
assert delta > 0

high = HIGH_FLOOR-ETA*HIGH_PRICE_BOUND-lam*delta*log2_upper
middle = MIDDLE_FLOOR-ETA*MIDDLE_PRICE_BOUND-lam*delta*Q(19, 50)
low = Anew*(2*S-1)-B-F-G
assert min(high, middle, low) > 0

print('PASS: all new packed-table and rational arithmetic checks.')
print('Underlying published certificate and soundness theorems are assumed.')
print('Pinned source commit:', DATA['commit'])
print('frequency cap:', P, '=', float(P))
print('increase over headline:', ETA)
print('high sum of stage maxima:', sum(max(row) for row in prices[:122]))
print('high average of exact affine bounds:', float(sum(high_bounds)/122))
print('certified high price bound:', HIGH_PRICE_BOUND)
print('certified middle price bound:', MIDDLE_PRICE_BOUND)
for rho, value in low_margins:
    print('low radius square margin', rho, ':', value, '~', float(value))
for name, value in [('high', high), ('middle', middle), ('low', low)]:
    print(name, 'positive floor:', value, '~', float(value))
