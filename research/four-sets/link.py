"""Integer checks for the mixed pair-link inequality and the light graph bound."""
from fractions import Fraction
from itertools import product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def fibres():
    # Affine dependence on a means endpoints suffice.
    for lo in product(range(2), repeat=4):
        for hi in product(range(2), repeat=4):
            for a in (Fraction(0), Fraction(1, 3)):
                z = (1 - a) / 2
                r = 1 - 3*a
                weights = (a, z, z, a)
                D = hi[3] * sum(w*x*(1-y) for w, x, y in zip(weights, lo, hi))
                M = int(not hi[3] and any(lo + hi))
                Q = hi[3] - lo[0]
                L = sum(layer[0]*(1-layer[3]) for layer in (lo, hi))
                H = sum(layer[3]*(1-layer[0]) for layer in (lo, hi))
                assert D + (1+a)*M >= (z*(sum(lo)-sum(hi)) + r*Q
                                         + r/2*(L-H) + a*L)
    print("PASS all 256 fibres at both endpoints")


def link():
    F = Fraction
    price = {}
    for d in range(19, 73):
        a = F(d-14, 3*d-14)
        assert (1-3*a)*(F(d, 7)-1) == 1+a
        assert a > F(1, 9)
        price[d] = a
    states = {0: F(0)}
    for k, target in enumerate([153,180,207,234,236,211,189,187,162]):
        if k:
            states = {s: min(states[s-d]+p for d,p in price.items() if s-d in states)
                      for s in range(19*k, 72*k+1)}
        best = max(s+9*q for s,v in states.items() for q in range(18)
                   if v+F(q,18) < 1)
        print(k, best)
        assert best == target
    assert price[72]*3+price[20] == F(2304,2323)
    assert F(7*236,12) + 117 - F(1,4) == F(3053,12)
    print("PASS link bound 236 and coefficient 3053/12")


if __name__ == "__main__":
    fibres()
    link()
