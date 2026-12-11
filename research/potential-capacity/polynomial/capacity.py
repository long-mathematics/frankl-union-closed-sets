"""Rational capacity evaluations and the two finite search cutoffs."""
from collections import Counter
from fractions import Fraction
from math import comb, prod

from check import BASE, NAMES, TOP


def capacity_bounds():
    # y = sqrt(x). Undisplayed coordinates are one. All entries lie in (0,1].
    F = Fraction
    tilts = ({}, {2:F(4,7)}, {0:F(4,7)}, {2:F(2,3),4:F(2,3)},
             {0:F(7,10),2:F(7,10)}, {2:F(5,8),4:F(5,6),6:F(5,8)},
             {0:F(2,3),2:F(6,7),5:F(2,3)})
    ratios = []
    for i,ys in enumerate(tilts):
        ratio = sum(prod(y if x & (1<<j) else 1/y for j,y in ys.items())
                    for x in BASE[i]) * F(1,len(BASE[i]))
        print(NAMES[i], "normalized capacity upper bound", ratio)
        ratios.append(ratio)
    # The largest component has nine points. Once nine consecutive
    # support sizes are excluded, strong induction excludes every larger one.
    best = {0:F(1)}
    for n in range(1,118):
        values = [best[n-TOP[i]]*ratios[i] for i in range(1,7) if n-TOP[i] in best]
        if values:
            best[n] = max(values)
    assert max(n for n,r in best.items() if 16*r>1) == 108
    assert all(16*best[n] <= 1 for n in range(109,118))
    print("Multivariate capacity alone: at most 108 points in non-isolated components.")


def six_components():
    # Six independent indicators of probability 5/7. Replacing any
    # probability by a greater one only lowers these scores.
    hist = {6-2*k:comb(6,k)*5**k*2**(6-k) for k in range(7)}
    budget = sum(c*s for s,c in hist.items()) + 15*sum(c*s for s,c in hist.items() if s>0)
    assert budget < 0 and sum(hist.values()) == 7**6
    for i in range(1,7):
        assert 7*max(sum(bool(x & (1<<v)) for x in BASE[i]) for v in range(TOP[i])) >= 5*len(BASE[i])
    print("Six-component positive-part upper bound times 7^6:", budget)


def exterior_columns():
    histogram = Counter()
    for mask in range(1 << 15):
        selected = [i for i in range(1,16) if mask & (1 << (i-1))]
        for i in selected:
            join = 0
            for j in selected:
                if j != i and j | i == i:
                    join |= j
            if join == i:
                break
        else:
            histogram[len(selected)] += 1
    assert max(histogram) == 7 and histogram[7] == 34
    print("Irredundant exterior-pattern systems, by size:", sorted(histogram.items()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    capacity_bounds()
    six_components()
    exterior_columns()
