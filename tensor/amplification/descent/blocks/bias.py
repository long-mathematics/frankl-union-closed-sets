"""Rational checks for bias.md. No numerical libraries."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def constants():
    scale = 10**18
    phi = Q(scale+isqrt(5*scale**2), 2*scale)
    upper = phi+Q(1, 2*scale)
    assert phi**2 < phi+1 and upper**2 > upper+1
    assert Q(".41982127") < 1/(4-phi) < 1/(4-upper) < Q(".41982128")
    assert 2-(4-upper)*Q(".425") < Q(".988")
    # Taylor lower bounds for exp(.694), exp(2.303). Bound the tail
    # for exp(1) starting at 1/21! by a geometric series.
    def partial(x):
        return sum(x**j/factorial(j) for j in range(21))
    assert partial(Q(".694")) > 2 and partial(Q("2.303")) > 10
    exp_upper = partial(Q(1))+Q(22, 21*factorial(21))
    tau = Q(".02")
    assert Q(".575")*6/exp_upper**5 > tau
    assert 2*Q(".575")*(1-Q(".694")/6) > Q("1.002")
    # h(a) <= a(1-ln a).
    loss = 2*Q(1, 10**8)*(1+8*Q("2.303"))/tau
    print("Exact-zero threshold in (.41982127, .41982128)")
    print("P0 b d remaining margin x 10^9 floored")
    for row in [(".405", ".45", ".0008"), (".419", ".499", ".001"),
                (".425", ".52", ".0001"), (".425", ".53", ".002")]:
        p, b, d = map(Q, row)
        assert 1-p >= Q(".575") and 0 < d <= Q(".002")
        assert phi*(1-Q(".38")) > 1+d
        margin = 1-(phi+(2-phi)/b)*p-loss-d
        assert margin > 0
        print(*row, margin*10**9//1)


def forecasts():
    # Three equally likely coarse states. Each has two equally likely
    # refinements. Test (5) by exact products encoding exponentiated
    # entropies, using phi > 8/5. All bit probabilities are quarters.
    def power(x, n):
        # exp(n h(x/n))
        return Q(n**n, x**x*(n-x)**(n-x))

    ent = [power(i, 4) for i in range(5)]
    pair = [power(i, 16) for i in range(17)]
    count = 0
    # Use b=1/2, a=0. In this case 2-A_b p-gamma R
    # is increasing in phi. The number of coarse states at probability
    # strictly between 0 and 1/2 is r.
    for z in product(range(5), repeat=6):
        r = sum(4 < z[i]+z[i+1] < 8 for i in range(0, 6, 2))
        e = u = Q(1)
        for x in z:
            e *= ent[x]
            for y in z:
                u *= pair[x*y]
        # ln e = 24 input nats, ln u = 576 output nats.
        # Weaken phi to 8/5 for shorter exact powers in these finite tests.
        coeff = 2*120-12*(24-sum(z))-16*r
        assert u**5 >= e**coeff
        count += 1
    print("Two-level forecast tables", count)


def replacement():
    # Compare coefficients of the formal subset entropy H(S) for a
    # nonuniform iid name law, including repetitions. The spaces use
    # weights (1,2,1)/4 and all prefix and list lengths below.
    def add(c, names, w):
        c[frozenset(names)] += w
    choices = (0, 1, 1, 2)
    for j in range(4):
        for k in range(1, 5):
            c = Counter()
            for names in product(choices, repeat=j+k):
                # Sum of conditional marginal entropies minus the joint one.
                for i in range(j, j+k):
                    add(c, names[:j]+(names[i],), 1)
                    add(c, names[:j], -1)
                add(c, names, -1)
                add(c, names[:j], 1)
                # Subtract k e_j and add the individual increments.
                add(c, names[:j+1], -k)
                add(c, names[:j], k)
                for i in range(j, j+k):
                    add(c, names[:i+1], 1)
                    add(c, names[:i], -1)
            assert all(v == 0 for v in c.values())
    print("Sampling with replacement, formal entropy identities", 16)


constants()
forecasts()
replacement()
