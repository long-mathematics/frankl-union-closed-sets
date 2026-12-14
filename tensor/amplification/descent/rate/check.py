"""Rational checks for the random trace rate. No third-party packages."""
from fractions import Fraction as F


def require(test):
    if not test:
        raise ArithmeticError("interval comparison failed")


def log_bounds(y):
    # Sum 12 terms of 2 atanh(z) and bound the positive remainder.
    z = (y-1)/(y+1)
    require(0 <= z <= F(7, 13))
    lo = 2*sum(z**i/i for i in range(1, 24, 2))
    return lo, lo + 2*z**25/(25*(1-z*z))


def main():
    start, end, grid = 3819, 5000, 10000
    cmin = F(start, grid)
    require((3-2*cmin)**2 > 5)
    rlo, rhi = log_bounds(F(20, 13))
    log2lo, log2hi = log_bounds(F(2))
    require(F(43, 100) < rlo < rhi < F(431, 1000))
    require(F(69, 100) < log2lo < log2hi < F(7, 10))
    require(F(62, 100)**11*F(5, 4) < F(1, 100))
    require(log_bounds(F(10, 3))[1] < F(5, 4))
    require(rlo-F(7, 10)-F(1, 100)+9*F(45, 1000) > F(12, 100))
    # The old denominator h(c)+cq log(q/c) decreases to log 2.
    require(2*(1-cmin)*log_bounds((1-cmin)/cmin)[1] < 1)
    require(cmin/(2*log2lo) < (10*cmin-1)/9)
    require(1/(2*log2lo) < F(10, 9))

    vmin = F(1)
    margins = {s: F(1) for s in range(3, 11)}
    for i in range(start, end):
        a, b = F(i, grid), F(i+1, grid)
        qlo, qhi = 1-b, 1-a
        xlo, xhi = 1-2*b, 1-2*a
        # F_0 is a lower bound on the pair gain divided by 1-2c.
        zhi = 1-qlo*qlo
        require(1-qhi*qhi >= F(1, 2))
        penalty = (b*b*max(0, F(6, 13)-a)**2
                   / (2*zhi*(1-zhi)*max(xlo, F(1, 13))))
        flow = a*(1-a)*(2+2*xlo*xlo/3) - penalty
        require(flow > 0)
        vlo = a*flow-rhi*(10*b-1)/9
        vmin = min(vmin, vlo)
        t_upper = log_bounds(20*(1-b)/(13-20*b))[1]
        h_upper = log2hi - xlo*xlo/2
        l_lower = log_bounds(1/qhi)[0]
        for s in margins:
            # h(y) >= y(1-log y) - y^2/(2(1-y)), y=q^s.
            ylo, yhi = qlo**s, qhi**s
            entropy = ylo*(1+s*l_lower)-yhi*yhi/(2*(1-yhi))
            # Collect the F_0 terms before bounding, with positive coefficient.
            require((s-2)*a-xhi > 0)
            gap = (rlo-h_upper+entropy-yhi*t_upper
                   + (s-2)*vlo - xhi*flow)
            margins[s] = min(margins[s], gap)
    require(vmin > F(45, 1000))
    print(end-start, "intervals. Absorbing coefficient exceeds 0.045.")
    for s, gap in margins.items():
        require(gap > 0)
        print("Order", s, "minimum margin in millionths at least", int(10**6*gap))
    print("Tail from order 11 and comparison with the earlier coefficient passed.")


if __name__ == "__main__":
    main()
