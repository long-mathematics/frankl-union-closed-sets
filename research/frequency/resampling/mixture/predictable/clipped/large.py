"""Endpoint constants for the estimate on the whole half-line L >= 32."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).with_name("check.py")))
b, v, C, A, K = [base[key] for key in ("b", "v", "C", "A", "K")]
exp_upper, require, log_upper = [
    base[key] for key in ("exp_upper", "require", "log_upper")]


def ln(x):
    # Rational upper bound for ln x, also for x below 1.
    if x >= 1:
        return log_upper(x)
    z = (1-x)/(1+x)
    require(0 <= z < 1)
    return -2*sum(z**i/i for i in range(1, 62, 2))


def main():
    beta, r, L = F(".79"), F(".30"), F(32)
    Z = K*beta*(1-r)/C
    c = F(".035")
    P = b+b*v*(5*ln(F(2))+c)/L
    require(b < P < F(".42813") < F(1, 2))
    require(b-r > Z*(P-r))
    require(C/(2*(C-F("1e-9"))) < 1-r)
    require(1-(1-exp_upper(-beta*L*b))*(P-(P-b)/b) < F(".64"))
    require(1-beta*b*v > F(".81"))
    const = F(1)
    loss = ycost = F(0)
    logu = F(0)
    for a, h in [(A-1, F(1)), (F(1), F(1, 2))]:
        u = h/(1-h*v)
        H = 1/(beta*b)-1/u
        require(0 < H < L and u*(L-H) > 4)
        const -= a*(h*ln(1/u)+ln(1+u*v)/v)/C
        loss += a*h*L*ln(L/(L-H))/C
        ycost += a*(5*ln(F(2))+ln(u))*(1+h*(v-r)*Z)/(C*L)
        logu += a*ln(u)
    require(Z+ycost < 1)
    require(const > c and loss < F("2.5"))
    tsum = (A+max(0, logu)/(5*(-ln(F(1, 2)))))/b
    tail = F(".64")*exp_upper(-1+beta*b*v*c)*tsum/(beta*C*v)
    require(tail < F("1.85"))
    require(F(".81")*F(69, 100)*5 > 1 and -ln(F(1, 2)) > F(69, 100))
    print("Cutoff, intersection, exponent and y coefficient passed.")
    print("Constant exceeds", (const*10**6)//1, "millionths.")
    for name, value in [("Logarithm loss", loss), ("Tail coefficient", tail)]:
        print(name, "below", 1+(value*10**6)//1, "millionths.")

    # One illustration of the formula. Enclose L and ln L separately.
    lo = 100*(3*(-ln(F(1, 2)))-ln(F(4, 5)))
    hi = 100*ln(F(10))
    require(32 < lo < hi)
    power = F(81)
    require(power**100 < lo**81)
    offset = (1-F("1.85")/power)*(-ln(128/lo)-7*ln(F(1, 2)))+c-F("2.5")/lo
    require(offset > 0 and b+b*v*offset/hi > F(".40739"))
    print("Frequency above 0.40739 at 10^100 rows.")


if __name__ == "__main__":
    main()
