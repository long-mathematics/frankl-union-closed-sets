"""Rational scalar checks for the order-mixture comparison. Python 3.10+."""
from fractions import Fraction as F
from functools import lru_cache


def require(statement):
    if not statement:
        raise ArithmeticError("comparison failed")


scale = 2**72
start = F(1, 4096)
tail = 16


def floor_dyadic(x):
    return F((scale*x.numerator)//x.denominator, scale)


def reduced(x):
    require(1 <= x <= 2)
    # ln x - ln y <= x-y for x >= y >= 1.
    y = floor_dyadic(x)
    z = (y-1)/(y+1)
    lo = 2*sum(z**j/j for j in range(1, 34, 2))
    hi = lo + 2*z**35/(35*(1-z*z)) + (x-y)
    return floor_dyadic(lo), floor_dyadic(hi)+F(1, scale)


ln2lo, ln2hi = reduced(F(2))


def log_bounds(x):
    require(x >= 1)
    k = 0
    while x > 2:
        k += 1
        x /= 2
    lo, hi = reduced(x)
    return lo+k*ln2lo, hi+k*ln2hi


@lru_cache(None)
def g(x, s):
    # g(s t) = h(y)/y at t = -ln(1-x), y = (1-x)^s
    y = (1-x)**s
    a, b = log_bounds(1/y)
    c, d = log_bounds(1/(1-y))
    return (floor_dyadic(a+(1-y)/y*c),
            floor_dyadic(b+(1-y)/y*d)+F(1, scale))


def ratio_at_zero(s):
    # Uniform lower bound on g(s t)/g(t) for 0 < x <= start.
    return s*(1-start)*(1-log_bounds(F(s))[1]/(1+12*ln2lo))


def alpha(s):
    return 2 - F(1, 2**(s-2))


def price(s, low, r):
    # D(z||u) + r alpha_s (u-1/2) is bounded below by this expression.
    # For the tail discard the entropy and use the smallest linear
    # and largest quadratic coefficient for all orders >= tail.
    return r*alpha(s)*(F(1, 2)-(1-low)**s) - (r*(2 if s == tail else alpha(s)))**2/8


def endpoints(s, low, high, r):
    # Evaluate a pure pair or a mixture of order two and order s.
    q = 1-high
    eta = F(1, 2*(s-2)) if s > 2 else F(0)
    if r:
        reserve = (1-eta)*price(2, low, r)+eta*price(s, low, r)
        require(reserve > r/200)
        target = 1-(reserve-r/200)/F(".694")
    else:
        target = F("1.001")
    require(0 < target <= F("1.001"))
    a = (1-eta)*q
    b = eta*q**(s-1) if s < tail else F(0)
    require(a*ratio_at_zero(2)+b*ratio_at_zero(s) > target)

    def gap(x):
        return a*g(x, 2)[0]+(b*g(x, s)[0] if b else 0)-target*g(x, 1)[1]

    x = start
    v = gap(x)
    count = 0
    while x < high:
        y = min(high, F((103*x*10**7)//100, 10**7))
        require(x < y)
        w = gap(y)
        # Concavity of the two positive terms, upper chord error for g(t).
        error = target*(y-x)**2/(8*x*(1-y)**2)
        require(min(v, w) > error)
        count += 1
        x, v = y, w
    return count


def main():
    require(ln2hi < F(".694"))
    d = F(".40168")
    require((1-2*d)*F(".41") <= d*d/2)
    require(F(".382") >= (3-F("2.236"))/2 and F("2.236")**2 < 5)
    bands = [
        (F(0), F(1,3), F(0)),
        (F(1,3), F(".34"), F(".3")),
        (F(".34"), F(".35"), F(".35")),
        (F(".35"), F(".36"), F(".4")),
        (F(".36"), F(".37"), F(".5")),
        (F(".37"), F(".375"), F(".55")),
        (F(".375"), F(".38"), F(".6")),
        (F(".38"), F(".382"), F(".6")),
    ]
    for lo, hi, r in bands:
        count = sum(endpoints(s, lo, hi, r) for s in range(2, tail+1))
        print(f"Band [{lo}, {hi}], r={r}, {count} intervals passed")
    print(f"Included the small-x estimate, the pure pair and the tail from order {tail}.")


if __name__ == "__main__":
    main()
