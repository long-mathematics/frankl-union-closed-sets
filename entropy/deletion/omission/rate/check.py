"""Rational comparisons for the two trace lengths. Python 3.10+."""
from fractions import Fraction as Q

if not __debug__:
    raise SystemExit("Enable assertions")


def log_bounds(y):
    # ln y = 2 atanh((y-1)/(y+1)), with a geometric tail.
    assert 1 <= y <= 4
    z = (y-1)/(y+1)
    lo = 2*sum(z**i/i for i in range(1, 62, 2))
    return lo, lo + 2*z**63/(63*(1-z*z))


def entropy(p, side):
    return sum(t*log_bounds(1/t)[side] for t in (p, 1-p))


b, nu = Q(11228676, 27779183), Q(889, 1389)
z = 2*b-b*b
R, eta = Q(".247"), Q(".0001")
assert Q(".404") < b < Q(".405")
assert 2*log_bounds(1/z)[1] < log_bounds(1/b)[0]
assert entropy(z, 1) < entropy(b, 0)
assert entropy(b, 1)-entropy(z, 0) < Q(".02422")
t0, t1 = log_bounds(Q(9, 4))
l0, l1 = log_bounds(1+Q(5, 4)*b)
assert 2*b*t1-l0 < R and z*t0-l1 > Q(".1141")


def test(name, x):
    assert x > Q(".70")
    print(name, "lower bound in millionths", x*10**6//1)


test("long", nu*(1-Q(".11")**2-eta)+((1-nu)*Q(".1141")-Q(".02422"))/R)
for t in [Q(".11"), Q(".405"), Q(1)]:
    chi = t*t if t < Q(".405") else max(Q(".298")*t,
                                          Q(".405")**2+Q(".191")*(t-Q(".405")))
    test("short "+str(t), nu+(1-nu)*t*(2-t)-chi-nu*eta)

alpha = Q(".70")*b
beta = 2*alpha/(1-2*b)**2
assert alpha > Q(".28294832") and beta > Q("15.41891")
print("frequency coefficient", alpha)
print("column coefficient", beta)
