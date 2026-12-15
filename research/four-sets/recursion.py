"""Check the local inequality and the five-set example by exact arithmetic."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def step(c, k, n):
    b = 2**c - 2
    if k is None:
        return F(n, b+1) - 1
    assert 2*k >= b
    den = 2*(b+1)*k + b
    a, h = F(2*k-b, den), F(b+2, den)
    assert 2*h*k == 1+a and a+b*(a+h) == 1
    return (n*a-1)/(1+n*h)


def fibres(c):
    # At scale b*(b+1), check both endpoints of a+b*z=1, 0<=a<=z.
    b = 2**c - 2
    layers = list(product(range(2), range(b+1), range(2)))
    for (E,B,A),(e,t,u) in product(layers, repeat=2):
        M = int((E or B or A or e or t) and not u)
        m = int((E or B) and not A) + int((e or t) and not u)
        for a,z in [(0,b+1),(b,b)]:
            h = z-a
            # At least max(B-t,0) middle traces are lost.
            D = u*(a*E*(1-e) + z*max(B-t,0))
            rhs = z*(E+B+A-e-t-u)+2*h*(u-E)-h*(A+u-E-e)+a*m
            assert D+(b*(b+1)+a)*M >= rhs
    print("PASS core size", c, "layer pairs", len(layers)**2)


if __name__ == "__main__":
    for c in range(2, 7):
        fibres(c)
    x = step(4, None, 240)
    y = step(3, x, 63)
    assert x == 15 and y == F(9,5) and step(2,y,8) == 0
    print("PASS five-set example")
