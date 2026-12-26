"""Independent small-cube tests of the transfer and column inequalities."""
from collections import Counter
from fractions import Fraction
from math import lcm


def families(d):
    for code in range(1, 1 << (1 << d)):
        rows = [i for i in range(1 << d) if code >> i & 1]
        if all(code >> (a & b) & 1 for i, a in enumerate(rows) for b in rows[:i]):
            yield rows


def require(ok):
    if not ok:
        raise ValueError("small cube check failed")


def check(d, rows):
    n = 1 << d
    cl = []
    for y in range(n):
        xs = [x for x in rows if x & y == y]
        target = n - 1
        for x in xs:
            target &= x
        cl.append(target if xs else -1)
    shadow = [i for i in range(n) if cl[i] >= 0]
    sizes = Counter(cl[y] for y in shadow)
    scale = lcm(*sizes.values())
    directions, ratios = [], []
    for i in range(d):
        bit = 1 << i
        edges = []
        for y in shadow:
            if y & bit:
                continue
            x = cl[y | bit]
            lost = ((x & ~(y | bit)) & ~cl[y]).bit_count() if x >= 0 else 0
            edges.append((y, y | bit, lost))
        directions.append(edges)
        # On the face i=0, count all points outside the shadow of rows
        # omitting i. This includes points outside the whole shadow.
        size = sum(1 for y in range(n) if not y & bit and
                   (cl[y] < 0 or cl[y] & bit))
        ratios.extend(Fraction((d-1)*z - 2*sum(t.bit_count() for t in range(z)), z)
                      for z in range(1, size + 1))
    c = min([Fraction(1)] + ratios)
    cuts = {0} | {scale*k//j for j in sizes.values() for k in [1, 2]}
    sign_sum = sum(2*x.bit_count() - d for x in rows)
    # All values below are multiplied by scale. Common powers of 2
    # in the cube measure are suppressed on both sides.
    reciprocal = [scale//sizes[x] if x >= 0 else 0 for x in cl]
    for exponent in [0, 1]:
        W = [0 if x < 0 else 1 << (exponent*(d-x.bit_count())) for x in cl]
        for a in cuts:
            h = [w*max(0, v-a) for w, v in zip(W, reciprocal)]
            g = [w*min(v, max(0, 2*v-a)) for w, v in zip(W, reciprocal)]
            total = 0
            for edges in directions:
                lhs = sum(abs(h[y]-h[z]) for y, z, lost in edges)
                rhs = 2*sum(g[z]*lost for y, z, lost in edges)
                require(lhs >= rhs)
                total += rhs
            require(total >= 2*c*sum(g[y]*(cl[y] & ~y).bit_count() for y in shadow))
            if exponent == 0:
                r = [min(u, a) for u in reciprocal]
                bd = sum(abs(r[y]-r[z]) for edges in directions for y, z, lost in edges)
                require(sign_sum*scale + bd <= 2*sum(
                    (reciprocal[y] - c*g[y])*(cl[y] & ~y).bit_count() for y in shadow))
    return 2*len(cuts)*d


if __name__ == "__main__":
    num, comparisons = 0, 0
    for d in range(1, 5):
        counts = [check(d, rows) for rows in families(d)]
        print(f"d={d}  {len(counts)} families  {sum(counts)} comparisons")
        num += len(counts)
        comparisons += sum(counts)
    require((num, comparisons) == (5096, 214246))
