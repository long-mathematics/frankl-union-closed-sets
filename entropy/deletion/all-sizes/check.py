"""Extra checks for all sizes. Python >= 3.10, standard library only."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util

if not __debug__:
    raise SystemExit("Enable assertions")


def exp_bounds(t):
    t = F(t)
    assert 0 <= t <= 5
    term = total = F(1)
    for i in range(1, 31):
        term = term*t/i
        total += term
    return total, total + term*t/(31-t)


a, eps = F(".40181760"), F("1e-9")
C, K, A = F("1.299"), F("1.863602701"), F("1.799")
b = a*C/(C-eps)
assert b == F(2609805312, 6494999995)
slope = 1+1/(1-2*a)
assert F("6.0925624144") < slope < 7
print("Slope", slope, "> 6.0925624144")
assert exp_bounds(5)[1] < 200
spec = importlib.util.spec_from_file_location("short", Path(__file__).resolve().parents[1]/"short.py")
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)
s.P = int(a*s.B)
assert F(s.P, s.B) == a
for H in (5, 9):
    s.run(H*s.B)

# Large sizes. N > m/2-1, m >= exp(40).
m_min = exp_bounds(1)[0]**40
inv = 1/(m_min/2-1)
dmax, dbase = F(".694"), F(".183")
assert exp_bounds(dmax)[0] > 2+inv
assert exp_bounds(dbase)[0] > 2-2*a+inv
r, beta = F(".35"), F(".70")
assert b-r > K*dmax/(40*C)
assert b-r > (1-r)*K*(dmax/40+beta*(a-r))/C
assert a*C <= (1-r)*(C-eps)
assert r*(1-r) == F(".2275")
lam = 40*beta
tail = F(".0132")
assert 1/(exp_bounds(1)[0]*lam) < tail
cap = F("3.35")
assert exp_bounds(3*a)[1] < cap
assert 3+lam*(cap-1-3*r)/(lam*r-1) < 10
assert F(".99") > 2*a and 17*a-7*F(".99") < 0
err = F(".001")
assert 100*cap/m_min < err
charge = (1-r)*K/b
constant = 3*C*r*(1-r)-A*(10*tail+err)-charge*dbase
cx = 40*C/b-10*A-2*charge
cy = 40*(C/b-charge*beta)-3*A
assert constant > F(".09") and cx > 100 and cy > 0
for label, value in [("constant", constant), ("x coefficient", cx), ("y coefficient", cy)]:
    print(label, ">", (value*10**6).__floor__()-1, "/ 1000000")
