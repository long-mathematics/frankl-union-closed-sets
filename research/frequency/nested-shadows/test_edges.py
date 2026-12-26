"""Small examples for the nested transfer and downset boundary inequalities.

This diagnostic uses actual cube edges. It neither reads the certificate
nor imports the proof checker.
"""
from collections import Counter
from fractions import Fraction as F
from math import lcm


def require(ok):
    if not ok:
        raise ValueError("failed direct comparison")


def downsets(d):
    if d == 0:
        return [0, 1]
    lower = downsets(d-1)
    return [a | (b << (1 << (d-1))) for a in lower for b in lower if b & a == b]


def check_stability():
    count = 0
    for d in range(1, 6):
        n = 1 << d
        for code in downsets(d):
            k = code.bit_count()
            if 3*k > n:
                continue
            points = [y for y in range(n) if (code >> y) & 1]
            directional = [sum(1 if y & (1 << i) == 0 else -1 for y in points)
                           for i in range(d)]
            require(3*(sum(directional)-2*k) >= k-max(directional))
            count += 1
    print("Small downsets checked:", count)


def intersection_families(d):
    for code in range(1, 1 << (1 << d)):
        rows = [i for i in range(1 << d) if code >> i & 1]
        if all(code >> (a & b) & 1 for i, a in enumerate(rows) for b in rows[:i]):
            yield rows


def internal(j):
    return sum(i.bit_count() for i in range(j))


def check_family(rows, d):
    n = 1 << d
    bits = [1 << i for i in range(d)]
    cl = []
    for y in range(n):
        witnesses = [x for x in rows if x & y == y]
        value = n-1
        for x in witnesses:
            value &= x
        cl.append(value if witnesses else -1)
    sizes = Counter(x for x in cl if x >= 0)
    shadow = [y for y, x in enumerate(cl) if x >= 0]
    biggest = max(sizes.values())
    J = [sizes[x] if x >= 0 else biggest+1 for x in cl]
    scale = lcm(*range(1, biggest+2))
    v = [scale//J[y] if cl[y] >= 0 else 0 for y in range(n)]
    arrows = []
    force = 0
    for bit in bits:
        edges = []
        for y in shadow:
            if y & bit:
                continue
            z = y | bit
            lost = 0 if cl[z] < 0 else (cl[z] & ~z & ~cl[y]).bit_count()
            edges.append((y, z, lost))
        arrows.append(edges)
        force = max(force, sum(1 for y in range(n)
                               if not y & bit and (cl[y] < 0 or cl[y] & bit)))
    c = min([F(1)] + [F((d-1)*m-2*internal(m), m) for m in range(1, force+1)])
    comparisons = 0
    for ell in range(2, biggest+2):
        high = [max(0, x-scale//ell) for x in v]
        tapered = [min(x, max(0, 2*x-scale//ell)) for x in v]
        for limit in range(ell, max(ell, biggest)+1):
            charged = 0
            for edges in arrows:
                raw = sum(high[y]-high[z] for y, z, _ in edges)
                exits = sum(high[y] for y, z, _ in edges if cl[z] < 0 or J[z] > limit)
                loss = 2*sum(tapered[z]*lost for y, z, lost in edges
                             if cl[z] >= 0 and J[z] <= limit)
                require(raw >= exits+loss)
                comparisons += 1
                charged += loss
            need = 2*c*sum(tapered[z]*(cl[z] & ~z).bit_count()
                           for z in shadow if J[z] <= limit)
            require(charged >= need)
        if 3*len(shadow) > n:
            continue
        actual = sum(2*x.bit_count()-d for x in rows)
        for q in {ell, 2*ell-1}:
            rhs = F(0)
            for j in sizes.values():
                tau = max(0, min(1, 2-F(j, ell))) * min(1, F(q, j))
                bonus = max(0, min(F(1, 3*q), F(1, j)-F(1, ell)))
                rhs += (1-c*tau)*F(2*internal(j), j)-F(2*j, max(j, ell))-j*bonus
            for r in range(ell, q):
                count = sum(j for j in sizes.values() if j <= r)
                rhs -= F((d-2)*count-2*internal(count), r*(r+1))
            require(actual <= rhs)
    return comparisons


if __name__ == "__main__":
    check_stability()
    for d, expected in enumerate([3, 13, 121, 4959], 1):
        counts = [check_family(rows, d) for rows in intersection_families(d)]
        require(len(counts) == expected)
        print(f"d={d}, {len(counts)} families, {sum(counts)} transfer comparisons")
