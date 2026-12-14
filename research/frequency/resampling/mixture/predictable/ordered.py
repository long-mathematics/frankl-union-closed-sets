"""Rational endpoint replay for the ordered, labelled certificate."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).with_name("shift.py")))
require = base["require"]
q = F(".59818240")
delta = base["q0"]-q
epsilon = F(1, 10**9)
price = F(".00000270")
rho = F(1, 16)
left, right = F(".620"), F(".625")


def minorant(grid):
    # Lower bound g_rho / rho on every mesh cell by a tangent or tail line.
    pivot = F(".94")
    require(pivot in grid and pivot**16 <= F(1, 2))

    def value(x):
        y = max(F(0), 2*x-1)
        return sum(y**j/(j*(j-1)) for j in range(2, 11, 2))

    v = [value(x) for x in grid]
    for i, (x, y) in enumerate(zip(grid, grid[1:])):
        if x >= pivot:
            for k in (i, i+1):
                v[k] = min(v[k], value(pivot)*(1-grid[k])/(1-pivot))
        else:
            t = (x+y)/2
            d = 2*sum(max(F(0), 2*t-1)**j/j for j in range(1, 10, 2))
            for k in (i, i+1):
                v[k] = min(v[k], value(t)+(grid[k]-t)*d)
    return v


def main():
    total, cost = base["tiny"](q, epsilon+price)
    log2hi = base["log_lower"](F(2))+F(2, 33*3**33)/(1-F(1, 9))
    require(log2hi-2*(q-F(1, 2))**2 < F(".674"))
    table = base["Table"]()
    base["low"](table, total, q, epsilon+price)
    slopes = {F(".615"): F(".0000457"), left: F(".0000441"),
              right: F(".000003")}
    gaps = []
    for grid, l, r, c, w, pos, neg in base["planes"](table):
        active = (l, r) == (left, right)
        require(active or r <= left or l >= right)
        slope = slopes.get(l, F(0))
        phi = minorant(grid) if active else [F(0)]*len(grid)
        add = [price*v+(slope*base["entropy_lower"](x) if slope else 0)
               for v, x in zip(phi, grid, strict=True)]
        for e in (l, r):
            vals = [2*((e-l)*p+(r-e)*m-delta*z)+h
                    for p, m, z, h in zip(pos, neg, w, add, strict=True)]
            bound = base["polynomial"](c, e, q)+base["support"](grid, vals, q)
            debit = price*(right-e)/rho if active else price*e if r <= left else 0
            gap = (bound-debit)/e-slope-total-epsilon
            gaps.append((gap, l, e))
    require(len(gaps) == 68)
    gap, l, at = min(gaps)
    print("68 high endpoints, minimum surplus per unit in trillionths",
          (gap*10**12)//1, "at", at, "on plane starting at", l)
    require(gap > 0)
    threshold = (1-q)*cost/(cost-epsilon)
    require(threshold > F(".4018176"))
    print("Ordered labelled threshold", threshold)
    print("Increase over shifted threshold", threshold-F(13049022663, 32474999500))


if __name__ == "__main__":
    main()
