"""Rational interval checks for the sampled count argument. No dependencies."""
from fractions import Fraction as F


def require(test):
    if not test:
        raise ArithmeticError("interval comparison failed")


def log_bounds(y):
    # Sum the first 12 terms for 2 atanh(z). Here 1 <= y <= 4.
    z = (y-1)/(y+1)
    require(0 <= z <= F(3, 5))
    lo = 2*sum(z**i/i for i in range(1, 24, 2))
    return lo, lo + 2*z**25/(25*(1-z*z))


def ceil(x):
    scale = 10**10
    return F(-((-x*scale)//1), scale)


def exp_upper(x):
    require(0 < x < F(1, 2))
    term = F(1)
    total = term
    for j in range(1, 13):
        term *= x/j
        total += term
    return total + term*x/(13-x)


def main():
    start, end, grid = 3819, 5000, 10000
    require((3-F(2*start, grid))**2 > 5)
    log2hi = ceil(log_bounds(F(2))[1])
    vmin, rmin = F(1), F(1)
    margins = {s: F(1) for s in range(3, 12)}
    for i in range(start, end):
        a, b = F(i, grid), F(i+1, grid)
        qlo, qhi = 1-b, 1-a
        xlo, xhi = 1-2*b, 1-2*a
        rlo = 2*a*log_bounds(2-b)[0] - xhi*log_bounds(1/qlo)[1]
        rhi = ceil(2*b*log_bounds(2-a)[1] - xlo*log_bounds(1/qhi)[0])
        require(0 < rlo < rhi < F(41, 100))
        rmin = min(rmin, rlo)
        ehi = ceil(exp_upper(rhi))
        require(b*ehi < 1)
        thi = ceil(log_bounds(qhi*ehi/(1-b*ehi))[1])
        require(thi < F(6, 5))
        # A = x F. Collect all F terms before using the lower bound.
        flow = a*qhi*(2+2*xlo*xlo/3+2*xlo**4/5)
        vlo = a*flow-rhi*(F(4, 5)*b+F(3, 50))
        vmin = min(vmin, vlo)
        h_upper = log2hi - xlo*xlo/2 - xlo**4/12
        l_lower = log_bounds(1/qhi)[0]
        for s in margins:
            ylo, yhi = qlo**s, qhi**s
            entropy = ylo*(1+s*l_lower) - yhi**2/2 - yhi**3/(6*(1-yhi))
            require((s-2)*a > xhi)
            margin = (rlo - h_upper + entropy - yhi*thi
                      + (s-2)*vlo - xhi*flow)
            margins[s] = min(margins[s], margin)
    require(vmin > F(".06") and rmin > F(".25"))
    require(F(".25")-log2hi-F(".62")**12*F("1.2")+10*F(".06") > F(".12"))
    require(F(4, 5)/2+F(3, 50) > F(4, 9))
    print(end-start, "intervals. R > 0.25 and v > 0.06.")
    for s, margin in margins.items():
        print("Order", s, "margin in millionths at least", int(10**6*margin))
        require(margin > 0)
    print("Tail from order 12 and comparison with the earlier coefficient passed.")


if __name__ == "__main__":
    main()
