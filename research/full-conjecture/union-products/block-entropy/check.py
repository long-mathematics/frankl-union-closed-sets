"""Exact checks for the two scalar estimates and the block compression."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

C = F(11, 6)
A = F(139, 100)
B = F(11, 100)


def log_bounds(x):
    assert x >= 1
    t = (x-1)/(x+1)
    low = 2*sum(t**i/i for i in range(1, 31, 2))
    return low, low + 2*t**31/(31*(1-t*t))


def limits(x):
    lo, hi = log_bounds(1+2*x)
    l, h = log_bounds(1+x)
    R = (1+2*x)*hi-2*(1+x)*l
    r = (1+2*x)*lo-2*(1+x)*h
    v = A*x*x+B*x-(x+C)*R
    d = 2*A*x+B-R-2*(x+C)*(hi-l)
    u = 2*A*x+B-r-2*(x+C)*(lo-h)
    return v, d, u


def scalars():
    assert 4*log_bounds(F(2))[1] < 2*A
    v, d, u = limits(F(3, 5))
    assert v > F(5,1000) and -F(3,1000) < d <= u < 0
    assert limits(F(7,10))[1] > 0
    assert 2*A - 4*log_bounds(F(11,8))[1] - 2*(C+F(3,5))/(F(8,5)*F(11,5)) > 0
    print("PASS logarithmic estimates for the diagonal bound")
    for left, right in [(0,1),(1,2),(2,3),(3,5),(5,8),(8,None)]:
        rows = []
        for t in range(10):
            if right is None:
                x, scale = F(left+t), 1
            else:
                x, scale = F(left+right*t, 1+t), (1+t)**9
            g = 2*sum(((x/(x+2))**j + x/(2*x+1)**j)/j for j in (1,3))
            d = x+C
            scale *= (x+2)**3 * (2*x+1)**3
            rows.append((scale*(d*g-F(7,2)*x),
                         scale*(F(27,50)*g*d*d-A*x*d-2*x)))
        for values in zip(*rows):
            assert min(coefficients(values)) >= 0
    assert A+B == F(3,2)
    assert F(23,50)*F(14,3) == F(161,75)
    assert F(38,11)*F(1,2)*F(2,7)*F(14,3) == F(76,33)
    print("PASS two polynomial comparisons on six intervals and constants")


def coefficients(ys):
    """Power coefficients from the Newton series at 0,...,9."""
    v = [F(0)] * len(ys)
    basis = [F(1)]
    for i in range(len(ys)):
        for j, c in enumerate(basis):
            v[j] += c*ys[0]
        ys = [b-a for a,b in zip(ys,ys[1:])]
        basis = [(u-i*w)/(i+1) for u,w in zip([F(0)]+basis,basis+[F(0)])]
    return v


def partitions(n):
    if not n:
        yield ()
        return
    i = 1 << (n-1)
    for P in partitions(n-1):
        yield P + (i,)
        for j in range(len(P)):
            yield P[:j] + (P[j]|i,) + P[j+1:]


def exterior(Fam, b):
    return {x & ~b for x in Fam if x & b}


def closed(Fam):
    return all(x|y in Fam for x in Fam for y in Fam)


def count():
    cases = 0
    for n in range(1,5):
        for mask in range(1, 1 << (1 << n)):
            rows = {x for x in range(1 << n) if mask >> x & 1}
            if not closed(rows):
                continue
            for P in partitions(n):
                cases += 1
                current = rows
                while True:
                    before = current
                    for b in P:
                        for j in range(n):
                            i = 1 << j
                            if b & i:
                                current = {x|i if x&b and x|i not in current else x
                                           for x in current}
                    if current == before:
                        break
                assert closed(current) and len(current) == len(rows)
                def supports(f):
                    return sorted(tuple(bool(x&b) for b in P) for x in f)
                assert supports(rows) == supports(current)
                for b in P:
                    assert len(exterior(current,b)) <= len(exterior(rows,b))
                    assert all(x|b in current for x in current if x&b)
                for x,y in product(current, repeat=2):
                    z = x|y
                    for b in P:
                        if x&b and y&b:
                            z |= b
                    assert z in current
    print("PASS compression and collision outputs through four points", cases)


if __name__ == "__main__":
    scalars()
    count()
