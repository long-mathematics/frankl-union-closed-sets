"""Twelve rational comparisons for the two-generator entropy allocation.

Run python3 -IB check.py. Only the standard library is required.
"""
from fractions import Fraction as Q


def require(test):
    if not test:
        raise ArithmeticError("failed comparison")


# Each line gives one interval of x, a Young parameter tau, and two
# certificates (endpoint A, B, a, b, lambda, omega). Units are hundredths.
DATA = (
    (50, 66, 82, (91, 111, 63, 46, 100, 0), (121, 76, 38, 77, 100, 0)),
    (66, 79, 64, (109, 88, 46, 61, 100, 0), (130, 54, 31, 100, 100, 0)),
    (79, 89, 42, (113, 71, 37, 73, 100, 0), (127, 38, 40, 100, 87, 58)),
    (89, 95, 27, (114, 52, 33, 93, 90, 49), (121, 24, 46, 100, 84, 62)),
    (95, 98, 15, (110, 39, 33, 100, 86, 57), (113, 23, 44, 100, 82, 64)),
    (98, 100, 7, (105, 31, 35, 100, 83, 61), (107, 21, 43, 100, 79, 69)),
)


def log_bounds(x):
    """Natural logarithm for x between 1 and 2."""
    require(1 <= x <= 2)
    t = (x - 1) / (x + 1)
    lower = 2 * sum(t**i / i for i in range(1, 20, 2))
    return lower, lower + 2 * t**21 / (21 * (1 - t*t))


LOW, HIGH = log_bounds(Q(2))
C = Q(72, 25)
require(C * HIGH < 2 and 3 * LOW > 2)


def upper_log(x):
    """Upper bound on log base two."""
    require(x > 0)
    shift = 0
    while x < 1:
        x *= 2
        shift -= 1
    while x > 2:
        x /= 2
        shift += 1
    return shift + log_bounds(x)[1] / LOW


def phi(x):
    """Lower bound on -x log2 x."""
    return -x * upper_log(x) if x else Q(0)


def log_max(w, d):
    """Upper bound on sup_{r>0} w log2 r - d r."""
    require(w >= 0 and d >= 0)
    if not w:
        return Q(0)
    require(d > 0)
    return w * (upper_log(w / (d * LOW)) - 1 / HIGH)


def quad(a, b):
    """Upper bound on sup_{s in [0,1]} a h(s) + b s."""
    require(a > 0)
    return a + b/2 + b*b/(4*C*a)


def endpoint(x, tau, data):
    y = 1 - x
    A, B, a, b, lam, omega = (Q(z, 100) for z in data)
    require(A >= x*(1+tau) and B >= y*(1+1/tau))
    require(0 <= a <= 1 and 0 <= b <= 1 and 0 <= lam <= 1)
    k = Q(3, 2)
    left, right = lam*phi(x), lam*phi(y)
    # Negative coefficients of the two exterior bounds r and t.
    d, e = k*A*(3-a)/6, k*B*(3-b)/6
    p = d+e+2*k*(A*(1-a)+B*(1-b))
    # Residuals times r in [s/2,s] and t in [u/2,u].
    rcoef = right-d+x*omega
    tcoef = left-e+y*omega
    s = k*(A*(1-7*a/3)+B*(1-b)) + max(rcoef/2, rcoef)
    u = k*(B*(1-7*b/3)+A*(1-a)) + max(tcoef/2, tcoef)
    score = (k*(A*a+B*b)-left-right+quad(A, s)+quad(B, u)
             + log_max(lam, p)+log_max(1-lam, omega))
    require(score < 0)
    return int(-score * 10**6)


def main():
    last = 50
    print("x range (percent)    lower gaps (millionths)")
    for i, j, tau, first, second in DATA:
        require(i == last and i < j <= 100 and tau > 0)
        low = endpoint(Q(i, 100), Q(tau, 100), first)
        high = endpoint(Q(j, 100), Q(tau, 100), second)
        print(f"  {i:2} .. {j:3}           {low:6} {high:6}")
        last = j
    require(last == 100)
    print(f"PASS  {2 * len(DATA)} endpoints, including both sides of each join")


if __name__ == "__main__":
    main()
