"""Rational checks for the 30,000-member frequency bound.

Run with Python 3 and assertions enabled. No external packages are used.
"""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run this script without -O")


def log_bounds(x):
    """Enclose ln(x) by the atanh series, for 1 <= x <= 5/2."""
    assert 1 <= x <= F(5, 2)
    z = (x - 1) / (x + 1)
    lo = sum(2 * z**j / j for j in range(1, 40, 2))
    return lo, lo + 2 * z**41 / (41 * (1 - z*z))


pl, ph = F("1.61803"), F("1.61804")
assert pl*pl - pl - 1 < 0 < ph*ph - ph - 1
lo2, hi2 = log_bounds(F(2))
lo5, hi5 = log_bounds(F(5, 2))
assert lo2 > F("0.69314") and 2*hi2 < F("1.4")
assert F("0.91629") < lo5 < hi5 < F("0.92")
assert 14*hi2 + log_bounds(F(30000, 2**14))[1] < F("10.31")

p0, c = F("0.4001"), F("0.38196")
t0, t1 = 1-p0, 1-c
assert 1/pl < t1
assert F(3, 2) - 2*(1-p0*t0)*F("0.92") > 0
b = 4 * (1-ph/2) * F("0.69314") * p0 * (1-2*p0)
A, B = 1+p0, 1+2*p0-p0*p0
for t in (t0, t1):
    assert 1-B*t*t > 0
    lower = (1-B*t*t)*F("0.91629") + F(3, 2)*A*t - F(11, 8) + b
    assert lower > F("0.30266")
    print("t =", t, "combined gain before 1/m exceeds 0.30266")

alpha = 1-t0*pl
assert 0 < alpha < F("0.029344")
for m, upper_log in ((4, F("1.4")), (30000, F("10.31"))):
    assert F("0.30266") - F(1, m) - F("0.029344")*upper_log > 0
    print("m =", m, "strictly positive margin")
print("All rational inequalities passed.")
