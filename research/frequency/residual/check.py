"""Exact arithmetic for the small-cap coupling. Python 3.10+, standard library."""
from fractions import Fraction as Q
from itertools import product
from math import factorial

if not __debug__:
    raise RuntimeError("Enable assertions.")


def exp_bounds(x):
    assert 0 <= x <= 6
    lo = sum(x**k/factorial(k) for k in range(41))
    return lo, lo+x**41/factorial(41)/(1-x/42)


def constants():
    q = Q(399, 400)
    assert exp_bounds(Q(".694"))[0] > 2
    assert exp_bounds(Q("5.9"))[1] < 400 < exp_bounds(Q(6))[0]
    assert Q(".694")*(1+1/Q("5.9")) < Q(".82")
    assert (1-q)*(1+6) == Q(".0175")
    assert exp_bounds(Q(".82")*Q(".06"))[1] < Q("1.051")
    assert Q(".245")**2 > Q(".06") and Q(".188")**2 > Q(".035")
    r = Q(".82")*Q("1.051")*Q(".245")+Q("1.051")/q**2*Q(".188")
    assert r <= Q(".42") and Q(".42")**2 < Q(".18")
    print("Near case, norm coefficient at most", r)
    ratio = 2*(2*q-1)/q*(1-Q("1.051")/(2*q*q))
    assert ratio > Q(".94")
    print("Far case, lower bound", ratio, "excess over .94", ratio-Q(".94"))


def B(x, y, c):
    return max(x*y, min(c, x, y))


def grid():
    count = 0
    for q, x, y in product([Q(i, 12) for i in range(6, 13)],
                           [Q(i, 20) for i in range(21)],
                           [Q(i, 20) for i in range(21)]):
        for c in (q*q, q*(1+q)/2, q):
            b = B(x, y, c)
            joint = b, x-b, y-b, 1-x-y+b
            assert min(joint) >= 0 and sum(joint) == 1
            assert joint[0]+joint[1] == x and joint[0]+joint[2] == y
            assert abs(b-c) <= abs(x-q)+abs(y-q)
            assert B(q, q, c) == c
            count += 1
    print("Transition and deviation checks", count)


def dilution():
    # Check the full law of the output probability after dilution,
    # including all new zero atoms. The pair need not be independent.
    count = 0
    for n in range(1, 6):
        for r in (Q(1, 5), Q(3, 4), Q(1)):
            for x, y in product([Q(0), Q(1, 2), Q(1)], repeat=2):
                c = Q(3, 4)
                raw = Q(2, 3)**n*B(x, y, c)
                law = {}
                for mask in product((0, 1), repeat=n+2):
                    k = sum(mask)
                    z = Q(2, 3)**n*int(all(mask[:n]))*B(mask[n]*x, mask[n+1]*y, c)
                    law[z] = law.get(z, 0)+r**k*(1-r)**(n+2-k)
                assert set(law) <= {0, raw} and sum(law.values()) == 1
                assert raw == 0 or law[raw] == r**(n+2)
                count += 1
    print("Diluted output laws", count)


constants()
grid()
dilution()
