"""Reprice the same certificate at a smaller omission mean.

Uses the lower convex envelope method of the weighted projection audit.
All arithmetic is rational. Run after the original pointwise replay.
"""
from fractions import Fraction as F
from functools import lru_cache
import gzip
from hashlib import sha256
from pathlib import Path
from runpy import run_path


checks = run_path(str(Path(__file__).with_name("check.py")))
require, tiny = checks["require"], checks["tiny"]

q0 = F("0.598196")
q = F("0.59818252")
epsilon = F("0.00000002")
delta = q0-q
unit = 10**8


class Table:
    def __init__(self):
        raw = gzip.decompress(Path(__file__).with_name("weights.txt.gz").read_bytes())
        require(sha256(raw).hexdigest() ==
                "ecaec062983105416987dd0513bb79bc939565a9902b47c04cbbfc6e1759dc8e")
        self.read = iter(map(int, raw.split())).__next__

    def skip(self, count):
        for _ in range(count):
            self.read()

    def mesh(self):
        nodes = [F(self.read(), unit) for _ in range(self.read())]
        require(nodes[0] == 0 and nodes[-1] == 1)
        require(all(x < y for x, y in zip(nodes, nodes[1:])))
        return nodes

    def knots(self, n):
        idx = [0] + [self.read() for _ in range(self.read())] + [n-1]
        require(all(i < j for i, j in zip(idx, idx[1:])))
        return idx

    def coefficients(self, count):
        return [F(self.read(), 10**10) for _ in range(count)]

    def linear(self, grid, idx):
        vals = [F(0)]*len(grid)
        for i in idx[1:-1]:
            vals[i] = self.coefficients(1)[0]
        for i, j in zip(idx, idx[1:]):
            for k in range(i+1, j):
                vals[k] = vals[i]+(vals[j]-vals[i])*(grid[k]-grid[i])/(grid[j]-grid[i])
        return vals

    def skip_anchor(self, n):
        self.skip(3)
        self.skip(3*(n-1)*(len(self.mesh())-1))

    def end(self):
        try:
            self.read()
        except StopIteration:
            return
        raise ValueError("trailing coefficients")


def support(grid, vals, q=q):
    # The line is checked at EVERY node, independently of the hull search.
    hull = []
    for x, y in zip(grid, vals, strict=True):
        while len(hull) >= 2:
            a, b = hull[-2]
            c, d = hull[-1]
            if (d-b)*(x-c) < (y-d)*(c-a):
                break
            hull.pop()
        hull.append((x, y))
    for (a, b), (c, d) in zip(hull, hull[1:]):
        if a <= q <= c:
            slope = (d-b)/(c-a)
            require(all(y >= b+slope*(x-a) for x, y in zip(grid, vals, strict=True)))
            return b+slope*(q-a)
    raise ArithmeticError("missing supporting line")


def polynomial(c, e, q=q):
    require(c[5] <= 0)
    return c[0]+2*c[1]*q+c[2]*q*q+2*e*(c[3]+c[4]*q)+c[5]*e*e


@lru_cache(None)
def log_lower(x):
    require(x >= 1)
    if x > 2:
        return log_lower(x/2)+log_lower(F(2))
    z = (x-1)/(x+1)
    return 2*sum(z**i/i for i in range(1, 32, 2))


def entropy_lower(x):
    if x in (0, 1):
        return F(0)
    h = x*log_lower(1/x)+(1-x)*log_lower(1/(1-x))
    return F(int(h*10**18), 10**18)


def low(table, total, q=q, epsilon=epsilon):
    delta = q0-q
    grid = table.mesh()
    n = len(grid)
    require(table.read() == n)
    table.skip(n)  # sigma, checked in the C++ replay
    idx = table.knots(n)
    table.skip_anchor(n)
    gaps = []
    right = 0
    for _ in range(table.read()):
        left = table.read()
        require(left == right)
        right = table.read()
        require(left < right)
        table.skip(1)
        c = table.coefficients(6)
        a, b, d, f = table.coefficients(4)
        require(f <= 0)
        v = table.linear(grid, idx)
        table.skip(2*n)
        loss = support(grid, [-2*delta*z for z in v], q)
        for e in (F(1, 8000), F(".366")):
            for r in (F(left, unit), F(right, unit)):
                value = polynomial(c, e, q) + 2*r*(a+b*q+d*e) + f*r*r + loss
                if right <= 1500000:
                    value += F(".035")*(F("2.846")*q-9*r)*e
                elif left < 18000000:
                    value += F(".035")*F("2.618")*q*e
                gaps.append(value/e-total-epsilon)
    require(len(gaps) == 100 and F(right, unit) >= F(".39"))
    require(9*F(".366")+q <= 10*F(".39"))
    require(min(gaps) > F(".00046"))
    print("100 low endpoints, surplus per unit > 0.00046")


def planes(table):
    require(table.read() == 4)
    for start, end, rho in [(366,480,0), (480,530,0), (530,570,11500000), (570,674,22000000)]:
        grid = table.mesh()
        n = len(grid)
        require(F(".62") in grid and table.read() == rho)
        right = start
        for _ in range(table.read()):
            left = table.read()
            require(left == right)
            right = table.read()
            require(left < right)
            table.skip(n)  # the two Gram groups follow the additive part
            for _ in range(2):
                table.skip(table.read()*n)
            table.skip_anchor(n)
            idx = table.knots(n)
            c = table.coefficients(6)
            w, pos, neg = [table.linear(grid, idx) for _ in range(3)]
            require(min(pos+neg) >= 0)
            l, r = F(left, 1000), F(right, 1000)
            yield grid, l, r, c, w, pos, neg
        require(right == end)
        table.skip(7*n*(n-1))  # two triangular tables of seven-entry records
    table.end()


def high(table, total):
    gaps = []
    for grid, l, r, c, w, pos, neg in planes(table):
        slope = F(".0000425") if (l, r) == (F(".620"), F(".625")) else F(0)
        add = [slope*entropy_lower(x) if slope else F(0) for x in grid]
        for e in (l, r):
            vals = [2*((e-l)*p+(r-e)*m-delta*z)+h
                    for p, m, z, h in zip(pos, neg, w, add, strict=True)]
            gap = (polynomial(c, e)+support(grid, vals))/e-slope-total-epsilon
            gaps.append((gap, e))
    require(len(gaps) == 68)
    gap, at = min(gaps)
    require(at == F(".625") and gap > F(43, 10**10))
    print("68 high endpoints, surplus per unit > 0.0000000043, minimum at", at)


def main():
    total, cost = tiny(q, epsilon)
    # h(q) <= log 2 - 2(q-1/2)^2
    require(log_lower(F(2))+F(2, 33*3**33)/(1-F(1, 9))-2*(q-F(1, 2))**2 < F(".674"))
    table = Table()
    low(table, total)
    high(table, total)
    threshold = (1-q)*cost/(cost-epsilon)
    require(threshold == F(13049022663, 32474999500))
    require(threshold > F(".40181748618"))
    print("Shifted labelled threshold", threshold)
    print("Increase over previous threshold", threshold-F(43495283, 108247250))


if __name__ == "__main__":
    main()
