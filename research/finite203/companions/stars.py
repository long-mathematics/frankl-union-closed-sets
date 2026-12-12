"""Check the numerical inequalities in stars.md, using only exact arithmetic."""
from fractions import Fraction as Q
from math import comb

if not __debug__:
    raise SystemExit("Run with assertions enabled")


def extend(c, rank, start, end):
    for v in range(start + 1, end + 1):
        c = v * c // (v - rank)
    return c


a4 = extend(11, 4, 8, 9)
a5 = extend(13, 5, 7, 9)
a6 = extend(25, 6, 8, 9)
a3 = (comb(9, 4) + 3 * a4) // 6
assert (a3, a4, a5, a6) == (30, 19, 76, 75)
caps = [1, 0, 0, a3, a4, a5, a6, 36, 9, 1]
omitted = sum((9 - j) * h for j, h in enumerate(caps))
assert omitted == 894 < 5 * 32 * 6
print("At least five leaves, incidence surplus at least", 9 + 5 * 32 * 6 - omitted)

# On ten exterior points.
a3 = 10 // 2
a4 = extend(11, 4, 8, 10)
assert (a3, a4) == (5, 31)
assert a3 + a4 == 36

# a_j <= c + t * a_(j+1), from immediate-subset counting.
def upper(j):
    return Q(comb(10, j + 1), 10 - j), Q(j, 10 - j)


assert upper(5) == (42, 1)
assert upper(6) == (30, Q(3, 2))
assert upper(7) == (15, Q(7, 3))
assert Q(1, 2) * upper(7)[1] - 2 == -Q(5, 6)
shortfall = int(3*a3 + 2*a4 + 42 + 30 + Q(15, 2) - 4)
assert shortfall == 152

# Cross-check by minimizing the costly higher ranks for each a5.
def higher(j, count):
    c, t = upper(j)
    return max(0, -((c - count) // t))


def gap(a5):
    row = [a5]
    for j in range(5, 9):
        row.append(higher(j, row[-1]))
    return 3*a3 + 2*a4 + sum((1-i)*n for i, n in enumerate(row)) - 4


assert max(gap(j) for j in range(comb(10, 5) + 1)) == shortfall

# Projection capacities and lower bounds on image contributions.
def p(b, j):
    return sum(comb(b, i) for i in range(min(b, j - 5) + 1))


for b, rate, row in [(2, Q(2, 3), [1, 3, 4, 4, 4, 4]),
                     (3, Q(3, 7), [1, 4, 7, 8, 8, 8]),
                     (5, Q(2, 13), [1, 6, 16, 26, 31, 32])]:
    assert row == [p(b, j) for j in range(5, 11)]
    assert all(j - 4 >= rate*p(b, j) for j in range(5, 11))
assert 6 - Q(2, 3)*p(2, 10) == Q(10, 3)
assert Q(2, 13)*(108-36) > 11
assert 6 + 4*1 == 10 and 6 + 4*2 >= 12
r3 = Q(3, 7) + Q(1, 8)
r2 = Q(2, 3) + Q(2, 4)
assert (r3, r2) == (Q(31, 56), Q(7, 6))
assert r2/2 >= r3 and (Q(10, 3)-12)/2 >= -12
assert 2*r3 > 1 and -2*r3*36 - 24 > -70

# h3 <= 48 + (2/7) h5, 2 h2 + h3 <= 102 + (3/7) h5.
c3, t3 = upper(3)
c4, t4 = upper(4)
c2, t2 = upper(2)
m, v = c3 + t3*c4, t3*t4
assert (m, v) == (48, Q(2, 7))
assert (2*c2 + (1+2*t2)*m, (1+2*t2)*v) == (102, Q(3, 7))
assert 1-Q(2, 7) >= Q(3, 7)*p(3, 5)
assert 1-Q(3, 7) - Q(2, 3)*p(2, 5) == -Q(2, 21)
assert -102 - comb(8, 3)*Q(2, 21) + Q(10, 3) == -104

# Both size-based bounds decrease in D. Both shadow bounds increase.
def size3(D):
    return r3*(D-36) - (D-75)


def size2(D):
    return r2*(D-36) + Q(10, 3) - 2*(D-75)


assert r3 < 1 and r2 < 2
assert min(size3(107), size2(107)) > 7
assert min(size3(135), -48 + Q(3, 7)*(136-36)) > -6
assert min(size2(160), -104 + Q(2, 3)*(161-36)) >= -22
surplus = min(15*10 + 8, 15*12 - 22)
assert surplus == 158 and surplus - shortfall == 6
print("Four leaves, all sizes, incidence surplus at least", surplus - shortfall)
