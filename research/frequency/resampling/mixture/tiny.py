
"""Rational checks for the interval 0 <= e <= 1/4000 in proof.md.

Use python3 -IB tiny.py. The comparisons are active even under python -O.
"""

from fractions import Fraction as F


def require(test):
    if not test:
        raise ArithmeticError("failed comparison")


def main(q=F(59834, 100000), epsilon=F(1, 200000)):
    k, w = F(191, 250), F(11, 500)
    a, b = k + F(3, 4), F(8, 5)
    target = 1 + k + w * F(37, 20) + epsilon
    u, v = F(27, 10), F(21, 10)
    # log(2) = 2 atanh(1/3), with a geometric upper bound on the tail.
    t = F(1, 3)
    log2 = 2 * sum(t**i / i for i in range(1, 20, 2))
    require(log2 + 2 * t**21 / (21 * (1 - t*t)) < F(694, 1000))
    upper = F(694, 1000)
    require(a * (1 + u*u + v*v) < F(439, 100)**2)
    require(u*u * 8 * (1 - q) / (3 * (1 + q) * upper) > F(265, 100)**2)
    require(v*v * w * b / upper > F(472, 1000)**2)
    require(2 * upper < F(118, 100)**2)
    # exp(1/20). After the linear term replace all factorials by 2.
    step = F(105132, 100000)
    z = F(1, 20)
    require(1 + z + z*z / (2 * (1 - z)) < step)
    require(step**46 < 10)
    p, r = F(174, 100), F(472, 1000)
    require(p*p < r*r * F(141, 10))
    for i in range(23, 140):
        x = F(i, 10)
        # (p-r sqrt(x+0.1)) * factor < 5
        factor = F(118, 100) * step**(i + 1) / (x + F(9, 10))
        left = p - 5 / factor
        require(left <= 0 or left*left < r*r * (x + F(1, 10)))
    print("Checked 117 intervals and the tail from 14.")
    slack = 2*q*a - target - F(25, 4000)
    require(slack > 0)
    print("PASS  excess per unit of entropy at least", slack)


if __name__ == "__main__":
    main()
