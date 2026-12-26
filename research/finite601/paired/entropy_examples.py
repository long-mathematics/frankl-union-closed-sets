"""Compare the scaled entropy rows to the formulas on explicit families.

Only algebraic identities are checked here. The examples need not satisfy
strict failure, the size assumptions or the stable column order.
"""
from fractions import Fraction as Q
from math import comb, isqrt
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import direct
from direct import closure, points, V
from paired import improve, loglower, loss
from products import comparisons, products
from gains import gains
from transitions import coupled

LO, HI = 601, 633


def test(family, values, base, stronger, corrected, trans):
    # direct.check counts paired bases with the scale for h=929.
    for key in list(values):
        if key and key[0] == 712:
            _, a, b, h = key
            choices = 15*comb(14, a)*comb(a, h)*comb(14-a, b-h)
            if choices:
                values[key] *= Q(min(choices, 15*929**2), min(choices, 15*HI**2))

    def evaluate(row):
        return sum(v*values[t] for t, v in row.items())

    def units(row):
        return Q(10**7, row[710, 0])*evaluate(row)

    m = len(family)
    s = {i: sum(not (A & i) for A in family) for i in points}
    r = {i: sum((A | i) in family for A in family if not A & i) for i in points}
    deficit = {i: Q(2*s[i]-m-1, 2) for i in points}
    centers = [i for i in points if (V ^ i) not in family]
    edge_sum = sum(r[i] for i in centers)
    pair_count = sum(r[i]*(s[i]-r[i]) for i in points)
    L = {t: evaluate(loss(t)) for t in range(1, 16)}
    assert 15*L[1] == sum(s[i]-r[i] for i in points)
    assert L[15] == 0

    # Use linear interpolation at 1/m, without the expanded coefficients.
    u = (Q(1, m)-Q(1, HI))/(Q(1, LO)-Q(1, HI))
    lower = Q(loglower(Q(LO)), 10**8)
    chord = (u*(loglower(Q(LO))+2)+(1-u)*(loglower(Q(HI))+2))/10**8
    alpha = Q(80901699, 10**8)
    rhs = (1-alpha)*m*m*chord - alpha*m*lower
    coef = Q(38196, 100000)*Q(loglower(Q(2)), 10**8)
    extra = Q(56, 25)*sum(deficit[i]*r[i] for i in points)
    first = extra + Q(56, 375)*sum(deficit[i]*(m-s[i]-r[i]) for i in points)
    first += Q(m*m, 15)*sum(Q(3, 2000)-Q(3, 125)*(Q(s[i], m)-Q(1, 2)) for i in points)
    offsets = (0, 0, 8, 16, 25, 36, 48, 62, 78, 96)
    for n, row in enumerate(base):
        k = 3+n//2
        # Each divergence entry is stored in units of 10^7.
        divergence = 10**7*sum(values[t] for t in row if t and t[0] in (710, 717))
        budget = divergence - rhs
        reward = Q(2*k, 15)*pair_count
        penalty = HI*sum(L[1]-L[t] for t in range(2, k+1))
        initial = budget + coef*(reward-penalty)
        assert units(row) == initial
        assert units(stronger[n]) == initial+extra

        early = 602*Q(comb(15-k, 2), 15*14)
        for e, b in enumerate((None, 300, 308, 316)):
            charge = penalty
            if b is not None:
                charge = 0
                for t in range(2, k+1):
                    a = b-2*offsets[t]
                    charge += 2*a*(L[1]-L[t])+Q(sum((s[i]-a)**2 for i in points), 30)
            full = reward - charge + early*edge_sum
            assert units(corrected[4*n+e]) == budget+first+coef*full

        c = (HI+1)//2
        mean = sum(deficit.values())/15
        square = sum(x*x for x in deficit.values())/15
        for e, b in enumerate((25*(k-2), 32*(k-2), 40*(k-2))):
            a = {d: isqrt((b*b)//d) for d in range(1, k)}
            largest = max(d*a[d] for d in a)
            rest = reward + 10*sum(L[t] for t in range(k+1, 15))
            for j in range(1, k):
                d = k-j
                rest += d*(4*a[d]-2*c)*(L[j]-L[j+1])
            rest -= 2*b*b*(1-(L[k]-mean)/(c-5))
            rest -= 2*largest*mean + Q(k-1, 2)*square
            rest += early*sum(r[i]-5 for i in centers)
            assert units(trans[3*n+e]) == budget+first+coef*rest


if __name__ == "__main__":
    direct.cached = list(improve(601, 929))
    base = comparisons(LO, HI)
    stronger = list(products(HI, LO))[-14:]
    corrected = list(gains(HI, LO))
    trans = list(coupled(HI, LO))
    assert (len(base), len(stronger), len(corrected), len(trans)) == (14, 14, 56, 42)
    rng = Random(1903)
    for j in range(6):
        seeds = [7, 56, 448]+[sum(rng.sample(points, 4+i%6)) for i in range(5+j)]
        family = closure(seeds)
        values = direct.check(family, j)
        test(family, values, base, stronger, corrected, trans)
        print(len(base)+len(stronger)+len(corrected)+len(trans), "entropy identities checked")
