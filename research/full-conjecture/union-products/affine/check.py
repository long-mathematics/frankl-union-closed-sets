"""Check the 16-position construction and the rational estimates."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations


def check(ok):
    if not ok:
        raise ArithmeticError("failed comparison")


def mul16(x, y):
    # Binary polynomials modulo X^4+X+1.
    z = 0
    while y:
        if y & 1:
            z ^= x
        y >>= 1
        x <<= 1
        if x & 16:
            x ^= 19
    return z


def maps9():
    # Integers a+3*b encode a+b*i over F_3, i^2=-1.
    for a,b in (divmod(j,3) for j in range(1,9)):
        for c,d in (divmod(j,3) for j in range(9)):
            yield tuple((a*x-b*y+c) % 3 + 3*((a*y+b*x+d) % 3)
                        for y in range(3) for x in range(3))


def blocks():
    base = (0,1,2,3,4,5,8,10,13)
    for a in (1,8,12,10,15):
        for b in range(16):
            sites = tuple(mul16(a, x) ^ b for x in base)
            for p in maps9():
                # 9 denotes the absorbing family. Its seven copies are identical.
                block = [9]*16
                for site, slot in zip(sites, p, strict=True):
                    block[site] = slot
                yield tuple(block)


def verify():
    design = list(blocks())
    check(len(design) == 5760)
    masks = Counter()
    singles, pairs = Counter(), Counter()
    for row in design:
        check(sorted(row) == list(range(9))+[9]*7)
        sites = [i for i,j in enumerate(row) if j < 9]
        masks[sum(1 << i for i in sites)] += 1
        for i in sites:
            singles[i, row[i]] += 1
            for j in sites:
                if j != i:
                    pairs[i,j,row[i],row[j]] += 1
    check(len(singles) == 16*9 and set(singles.values()) == {360})
    check(len(pairs) == 16*15*9*8 and set(pairs.values()) == {24})
    check(len(masks) == 80 and set(masks.values()) == {72})
    for i,j in combinations(range(9), 2):
        check(len(set((p[i],p[j]) for p in maps9())) == 72)
    print("5760 blocks, 80 masks, 72 assignments per mask")
    print("360 per active slot at each site, 24 per ordered active pair")
    print("size   max masks   size times max")
    # In a mask containing S, the specified pair receives each ordered
    # pair of active slots once. Sum the counts over all containing masks.
    contained = [0]*(1 << 16)
    for mask in masks:
        s = mask
        while s:
            contained[s] += 1
            s = (s-1) & mask
    maxima = [0]*17
    for s, count in enumerate(contained):
        r = s.bit_count()
        maxima[r] = max(maxima[r], count)
        if r >= 2:
            check(r*count <= 2*24)
    for r in range(2,10):
        print(f"{r:4} {maxima[r]:11} {r*maxima[r]:16}")
    check(sum(maxima[10:]) == 0)
    print("All 65536 subsets checked")


def constants():
    a, z = Q(3,5), Q(11,10)
    check((1-a*z)*z**3 >= 1-a)
    ratio = (1+a*(z**3-1))/z**2
    check(ratio == Q(5993,6050) and 2*ratio**80 < 1)
    check(Q(28,100) < 2*Q(39,100)**2)
    print("Tail bound and conditional variance constants passed")


if __name__ == "__main__":
    verify()
    constants()
    print("PASS")
