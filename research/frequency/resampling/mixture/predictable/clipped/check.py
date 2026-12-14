"""Rational interval proof of the two capped moment comparisons."""
from fractions import Fraction as F

b = F(2609805312, 6494999995)
v = 1-b
A, C, K = map(F, ("1.799", "1.299", "1.863602701"))
P = F(".42521")
scale = 10**16


def require(ok):
    if not ok:
        raise ArithmeticError("comparison failed")


def up(x):
    return F(-((-x*scale)//1), scale)


def exp_upper(x):
    require(abs(x) <= 16)
    term = total = F(1)
    for i in range(1, 61):
        term *= abs(x)/i
        total += term
    return up(total+term*x/(61-x) if x >= 0 else 1/total)


def log_upper(x):
    require(1 <= x <= 10)
    k = 0
    while x > 2:
        x /= 2
        k += 1
    z = (x-1)/(x+1)
    return (k*F(".693147180559946") +
            up(2*sum(z**j/j for j in range(1, 32, 2)) +
               2*z**33/(33*(1-z*z))))


def interval(lo, hi, params):
    beta, r, t1, d1, t2, d2 = map(F, params)
    z = K*beta/C
    require(0 < r < F(".4018176") < b < P < F(1, 2))
    require(b-r > z*(1-r)*(P-r))
    require(C/(2*(C-F("1e-9"))) < 1-r)
    low, high = beta*lo, beta*hi
    require(1-(1-exp_upper(-low*b))*(P-(P-b)/b) < F(".64"))
    ycoef = C*lo/b*(1-z*(1-r))
    costs = []
    for a, h, t, d in [(A-1, F(1), t1, d1), (F(1), F(1, 2), t2, d2)]:
        require(0 < low < high and t > 0 and d > 0)
        ycoef -= a*t*(1+h*(v-r)*z*(1-r))
        # Safe lower bound on exp(-low*d)-1+low*d.
        den = low*d-1
        require(den > 0)
        # lambda/(lambda*d-1) decreases. The tail bound is log-convex.
        k = up(t+low*(exp_upper(t*d)-1-t*d)/den)
        tail = F(".64")*max(exp_upper(lam*(P-d)-1)/lam for lam in (low, high))
        costs.append((a, k, t*(h*b*v-tail)))
    require(ycoef > 0)

    # Find a tangent by bisection. Its validity is independent of the search.
    left, right = F(0), P-b
    price = hi*C/b
    for _ in range(28):
        x = (left+right)/2
        if price > sum(a*k/(1+k*x) for a, k, _ in costs):
            right = x
        else:
            left = x
    x = up(x)
    value = price*(x+b-P)
    deriv = price
    for a, k, score in costs:
        value += a*(score-log_upper(1+k*x))
        deriv -= a*k/(1+k*x)
    return min(value-x*deriv, value+(P-b-x)*deriv)


def main():
    z = F(1, 3)
    require(2*sum(z**j/j for j in range(1, 32, 2)) +
            2*z**33/(33*(1-z*z)) < F(".693147180559946"))
    require(14*log_upper(F(10)) < F("32.24"))
    blocks = [
        (1600, 2200, ".70 .30 8 .41 4.5 .49"),
        (2200, 2800, ".755 .30 9.1 .405 5.6 .46"),
        (2800, 3150, ".79 .30 10 .403 6.5 .44"),
        (3150, 3224, ".806 .293 10.47 .404 6.97 .438"),
    ]
    last = 1600
    for start, end, line in blocks:
        require(start == last < end and (end-start) % 2 == 0)
        margin = min(interval(F(i, 100), F(i+2, 100), line.split())
                     for i in range(start, end, 2))
        print(start, end, "in hundredths, margin in millionths at least",
              (margin*10**6)//1)
        require(margin > 0)
        last = end
    require(last == 3224)
    print("812 intervals passed. Frequency >", P, "for m <= 10^14.")


if __name__ == "__main__":
    main()
