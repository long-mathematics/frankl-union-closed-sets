"""Exact scalar tests in nats. No dependence on the external replay."""
from fractions import Fraction as Q
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

path = Path(__file__).resolve().parents[3] / 'tensor/amplification/descent/orders/check.py'
spec = spec_from_file_location("order_checks", path)
orders = module_from_spec(spec)
spec.loader.exec_module(orders)
require, g = orders.require, orders.g
s = Q(".5958")


def product(upto, target, s=s):
    """Check s g(2t) >= target g(t) with 0 <= 1-exp(-t) <= upto."""
    require(s * orders.ratio_at_zero(2) >= target)

    def gap(x):
        return s*g(x, 2)[0] - target*g(x, 1)[1]

    def interval(x, y):
        lower = min(gap(x), gap(y)) - target*(y-x)**2/(8*x*(1-y)**2)
        if lower > 0:
            return 1
        require(y-x > Q(1, 10**10))
        z = (x+y)/2
        return interval(x, z) + interval(z, y)

    count = interval(orders.start, upto)
    print("x <=", upto, "ratio >=", target, "checked on", count, "chords")


def main():
    cutoff = Q(".34090")
    require(s*g(cutoff, 1)[0] > Q(".58"))
    product(cutoff, Q(".96438"))
    product(1-s, Q(".964024"))
    product(Q(1, 3), Q("1.07868"), Q(2, 3))
    r = Q(".0000206639")
    rho = Q(".000002")
    k = Q("1.389")
    alpha = (r-rho)/(2*s-1+Q(".03562"))
    require(0 < alpha < Q(".000332"))
    require(rho+alpha*(2*s-1) == r-alpha*Q(".03562"))
    require(Q(".00002842")-alpha*Q(".035976") > rho+alpha*(2*s-1))
    require(Q(".000024")-alpha*Q(".035976") > rho+alpha*(2*s-1))
    delta = (rho+alpha*(2*s-1))/(k+alpha)
    b = (1-s)/(1-delta)
    nu = (k-Q(".5")+alpha)/(k+alpha)
    print("alpha =", alpha, "delta =", delta)
    print("b =", b, "nu =", nu)
    require(b > Q(".40420516155") and nu > Q(".64"))
    require((1-s)/(1-r/k) < Q(".40420602"))
    require(1-(1-s)/Q(".425") > Q(".04894"))
    require(b > Q(2807169, 6944990) + Q(".00000457954"))
    excess = Q(".425")/b-1
    require(excess/(excess+Q(".07868")) < Q(".39536"))
    require(excess/nu < Q(".0804"))
    a = orders.ln2lo/(1+3*orders.ln2lo)
    require(1-Q(".39536")*(1-a*Q(".07868")) > Q(".73704")*Q(".829854"))


if __name__ == "__main__":
    main()
