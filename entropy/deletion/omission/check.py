"""Scalar inequalities for the omission-label argument. Python 3.10+."""
from fractions import Fraction as Q
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

if not __debug__:
    raise SystemExit("Enable assertions")


def exp_bounds(x):
    x = Q(x)
    assert 0 <= x <= 6
    total = term = Q(1)
    for k in range(1, 41):
        term *= x/k
        total += term
    return total, total+term*x/(41-x)


b = Q(11228676, 27779183)
nu = Q(889, 1389)
alpha = Q(".01")
eps = Q(".0005")/40
rmin, rmax = Q(".4042"), Q(".4045")
assert rmin < b < b+Q(".011")/40 < rmax
assert exp_bounds(".694")[0] > 2 and nu > Q(".64")
assert 1/Q(".5958") > Q("1.67") and 1/b > Q("1.67")
assert Q("1.67")*(40-Q(".694")) > 65
assert Q(".694")+Q(".011")/b < Q(".722")
assert Q(".722")/65 < Q(".012") and rmin-Q(".012") > Q(".392")
assert 4*(Q(".392")*Q(".608"))**2 > Q(".225")
assert rmin*(1-rmin) > Q(".2407") and 2*(1-rmin) < Q("1.22")
assert 2*eps/(1-rmax) <= Q(".00005")
a, k, cap = Q("5.5"), Q(22), Q(".85")
v = cap-rmin
assert a*(1-rmin) < k*(1-cap)
upper = exp_bounds(a*v)[1]
assert (upper-1-a*v)/v**2 < 42
assert (upper-1)/(1-cap) < 72
assert 42*(1-rmin) < 26 and (42+72)*eps < Q(".002")
assert cap-2*rmax == Q(".041")
for d in (Q(0), Q(".012")):
    h, t = Q(".041")+2*d, Q(".135")
    root = (2*d+Q(".0001")+h*h+t*t)/(2*t)
    lower = a*(Q(".2407")-Q("1.22")*d)-11*(root-h)-26*d-Q(".002")+Q(".225")
    margin = Q(".64")*lower+65*d-Q(".722")
    assert margin > Q(".034")
    print("d", d, "margin x 10^6 floored", margin*10**6//1)

# Large-size deletion applies with at most one omission per maximal column.
assert exp_bounds(1)[0]**40/2-1 > 40/Q(".0005")
# Small sizes. Previous linear estimate gives m>6n+1, hence N>5(m-1)/6.
assert exp_bounds("5.7")[1] < Q(5*400, 6)
assert exp_bounds("5.9")[1] < 401
assert b+alpha/Q("5.9") < Q(".406") < Q(".4167")
spec = spec_from_file_location("short", Path(__file__).resolve().parents[1]/"short.py")
short = module_from_spec(spec)
spec.loader.exec_module(short)
short.P = 406*short.B//1000
assert Q(short.P,short.B) == Q(".406")
for H in (57*short.B//10,9*short.B):
    short.run(H)

slope = 1+1/(1-2*b)
assert slope == Q(33101014,5321831) > Q("6.21985440725")
print("Limiting coefficient", slope)
# For m=521, ln m < 6.3 by the positive series.
assert exp_bounds("2.1")[0]**3 > 521
assert 520/(1+1/(1-2*b-2*alpha/Q("6.3"))) < 83
print("At 521 members at most 82 distinct nonzero columns")
