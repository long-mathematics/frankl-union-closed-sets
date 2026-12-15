"""Rational replay for the logarithmic continuation of the capped test."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import A, C, K, F, b, v, exp_upper, log_upper, require, up


def interval(lo, hi, P, params):
    beta, r, t1, d1, t2, d2 = map(F, params.split())
    z = K*beta/C
    require(0 < r < F(".4018176") < b < P < F(1, 2))
    require(b-r > z*(1-r)*(P-r))
    require(C/(2*(C-F("1e-9"))) < 1-r)
    low, high = beta*lo, beta*hi
    require(2 < low < high)
    f = up(1-P*(1-exp_upper(-low*b)))
    require(P/b < 2*(1-P))
    ycoef = C*lo/b*(1-z*(1-r))
    costs = []
    penalty = 0
    for a, h, t, d in [(A-1, F(1), t1, d1), (F(1), F(1, 2), t2, d2)]:
        require(t > 0 and d > 0)
        ycoef -= a*t*(1+h*(v-r)*z*(1-r))
        den = low*d-1
        require(den > 0)
        et = exp_upper(t*d)
        k = up(t+low*(et-1-t*d)/den)
        require(k > t)
        slope = -up(-(k-(k-t)*exp_upper(-low*d))/et)
        require(0 < slope < t)
        loss = up(t-slope+2*slope*slope*exp_upper(-F(1))/low)
        penalty += a*loss*f*max(exp_upper(lam*(P-d)-1)/lam for lam in (low, high))
        costs.append((a, k, t*h*b*v))
    require(ycoef > 0)
    penalty = up(penalty)
    width = P-b
    decay = (1-exp_upper(-(low-2)*width))/width
    left, right = F(0), width
    rate = hi*C/b
    price = rate + penalty*decay
    for _ in range(25):
        x = (left+right)/2
        if price > sum(a*k/(1+k*x) for a, k, _ in costs):
            right = x
        else:
            left = x
    x = up(x)
    value = price*x-rate*width-penalty
    deriv = price
    for a, k, score in costs:
        value += a*(score-log_upper(1+k*x))
        deriv -= a*k/(1+k*x)
    return min(value-x*deriv, value+(width-x)*deriv)


def main():
    require(__debug__)
    z = F(1, 3)
    ln2 = F(".693147180559946")
    require(2*sum(z**j/j for j in range(1, 32, 2)) +
            2*z**33/(33*(1-z*z)) < ln2)
    require(14*log_upper(F(10)) < F("32.24"))
    require(15*log_upper(F(10)) < F("34.54"))
    # Stability estimate (8) with U=ln 2. Upper bound lambda by 0.189.
    require(3**750 < 2**1189)
    require(2*sum(z**j/j for j in range(1, 32, 2)) > F(".693147"))
    p = F(".42506")
    delta = ((1-2*p)*F(".693147")-2*F(".189")*p*(ln2-F(1, 2)))/(1+3*ln2)
    require(delta > 0 and 60*2*p*(1-delta)*ln2 < F("34.54"))
    blocks = [
        (1600, 2200, ".70 .30 8 .41 4.5 .49"),
        (2200, 2800, ".755 .30 9.1 .405 5.6 .46"),
        (2800, 3100, ".79 .30 10 .403 6.5 .44"),
        (3100, 3210, ".797 .295 10.7 .385 7 .415"),
        (3210, 3224, ".802 .295 11 .384 7.3 .413"),
        (3224, 3330, ".804 .294 11.02 .384 7.32 .413"),
        (3330, 3400, ".808 .294 11.12 .386 7.36 .413"),
        (3400, 3454, ".81 .294 11.14 .386 7.47 .413"),
    ]
    last = 1600
    for start, end, params in blocks:
        require(start == last < end and (end-start) % 2 == 0)
        require(end <= 3224 or start >= 3224)
        cap = F(".42613") if end <= 3224 else p
        margin = min(interval(F(i, 100), F(i+2, 100), cap, params)
                     for i in range(start, end, 2))
        print(start, end, "in hundredths, P =", cap, "margin in millionths at least",
              (margin*10**6)//1, flush=True)
        require(margin > 0)
        last = end
    require(last == 3454)
    print("927 intervals passed. Frequency > 0.42613 through 10^14 members.")
    print("Frequency > 0.42506 through 10^15 members or on at most 60 points.")


if __name__ == "__main__":
    main()
