"""Exact checks for the fixed threshold."""
from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise SystemExit("Enable assertions")

def exp_lower(x):
    return sum(x**i/factorial(i) for i in range(21))

u = Q(".595")
for s, raw in enumerate((".694","1.099","1.387","1.610","1.792","1.946"),2):
    a = Q(raw)
    assert exp_lower(a) > s
    lower = s*u**(s-1)*(1-a/10)
    gap = lower-(Q("1.107")-Q(s-2,5))
    assert gap > 0
    print("Order",s,"gap x 10^6 floored",gap*10**6//1)
assert Q("1.107")-Q(6,5) < 0
assert Q("1.107")-Q(".405")*Q(".2")/(5*Q(".4")**2) > Q("1.005")
e_hi = exp_lower(Q(1))+Q(22,21*factorial(21))
assert u*10/e_hi**9 > Q(".0007")
print("Fixed threshold and order average checked")
