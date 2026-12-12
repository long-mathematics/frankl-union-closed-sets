"""Exact checks for the two sunflower product proofs. Python 3.10+."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def constants():
    assert 2**281 > 17**68
    assert 3**12 > 2**19
    assert (Q(5, 4))**4 > 2 and (Q(3, 2))**2 > 2
    # ln(v) from the positive series in z=(v-1)/(v+1).
    def bounds(v):
        z = (v - 1) / (v + 1)
        h = sum(2*z**j/j for j in range(1, 32, 2))
        return h, h + 2*z**33/(33*(1-z*z))
    lo, hi = bounds(Q(2))
    assert Q(69, 100) < lo < hi < Q(70, 100)
    assert bounds(Q(8, 3))[1] < Q(99, 100)
    root = Q(141, 100)
    assert root**2 < 2 < Q(3, 2)**2
    assert root-1-hi/2 > Q(1, 25)
    assert root/2-1+lo/2 > Q(1, 25)
    delta = Q(1, 65536)
    assert 1/(1+delta) > Q(99, 100)
    # n >= 16. Both 2^-n and n/2^n are decreasing.
    x = 5*delta
    assert Q(1, 2) - 16*x/(1-2*x) > Q(48, 100)
    assert Q(48, 100) - 33*x > Q(2, 5)
    assert root*Q(2, 5) > Q(1, 2)
    assert Q(4, 3)**2 < 2 and 16*lo > 8
    assert Q(3, 2)*delta*Q(3, 2) < Q(1, 1000)
    for c in (0, Q(1, 2)):
        assert root*(1+c)/(hi*Q(1001, 1000)) > 2+c/2
    assert 2*root/Q(1001, 1000) > 2
    assert (1-delta)**2/(1+delta) > Q(1, 2)
    assert (1+4*delta)**4 < 2


def families(n):
    for mask in range(1, 1 << (1 << n)):
        family = {i for i in range(1 << n) if mask >> i & 1}
        if all(i | j in family for i in family for j in family):
            yield family


def partitions(mask):
    if not mask:
        yield ()
        return
    b = mask & -mask
    for parts in partitions(mask ^ b):
        yield parts+(b,)
        for j, p in enumerate(parts):
            yield parts[:j]+(p | b,)+parts[j+1:]


def unions(parts):
    out = {0}
    for b in parts:
        out.update([x | b for x in out])
    return out


def traces(n):
    cases = 0
    top = (1 << n) - 1
    fs = list(families(n))
    for core in range(1, top):
        for petals in partitions(top ^ core):
            cube = unions(petals)
            B = {0} | {core | p for p in cube if p}
            for A in fs:
                cases += 1
                out = {a | b for a in A for b in B}
                u = len(out)
                t = sum((a & core) != core for a in A)
                for v in {a & core for a in A}:
                    D = {a & ~core for a in A if a & core == v}
                    a = len(D)
                    f = sum(any(p & x == p for p in petals) for x in D)
                    ud = len({x | y for x in D for y in cube})
                    assert ud+f <= len(cube)*a
                    assert u >= ud+t-(a-f if v != core else 0)
                    incomplete = sum(p & x != p for x in D for p in petals)
                    assert ud**(2*a) >= a**a * 4**incomplete
    return cases


def sides(degrees):
    # Every isolated vertex is exterior or hidden. Every other vertex
    # is exterior or internal. Only the former has a private observation.
    n = len(degrees)
    for ext in range(1 << n):
        hide = sum(1 << i for i in range(n)
                   if not degrees[i] and not (ext >> i & 1))
        inside = ((1 << n)-1) ^ (ext | hide)
        many = any(d >= 2 and inside >> i & 1 for i, d in enumerate(degrees))
        one = any(d == 1 and inside >> i & 1 for i, d in enumerate(degrees))
        yield (n, ext, hide, inside.bit_count(), many, one)


def lifts(left, right, i_left, i_right, u, N, D2):
    m, _, h, r, _, _ = left
    n, _, j, s, _, one = right
    k, l = h.bit_count(), j.bit_count()
    a = 1 << (m-k)
    extra = a*((1 << k)-1)
    if i_right and (l or one):
        assert 2*(u-N-extra) >= a
    else:
        assert u >= N+extra
    if k and not (l+r+s) and i_left:
        assert u >= N+extra+(1 << n)-1
    # (4) after multiplying by 2^D. Check the smaller of the
    # two right sides by squaring integers, including odd 2D.
    w = 2*((1 << k)-1)+int(i_right and bool(l+s))
    twice = 2*u - a*w
    case1 = twice >= 0 and twice**2 >= 4 << D2
    case2 = (u << n)**2 >= ((1 << n)+4*w)**2 << D2
    assert case1 or case2


def graphs(m, n):
    count = 0
    inputs = list(product(range(1 << m), range(1 << n)))
    for mask in range(1 << (m*n)):
        edges = [(i, j) for i in range(m) for j in range(n)
                 if mask >> (i*n+j) & 1]
        bits = [sum((((x >> i) | (y >> j)) & 1) << k
                    for k, (i, j) in enumerate(edges)) for x, y in inputs]
        dl = [sum(i == v for i, _ in edges) for v in range(m)]
        dr = [sum(j == v for _, j in edges) for v in range(n)]
        for L, R in product(sides(dl), sides(dr)):
            _, a, h, r, p, _ = L
            _, b, j, s, q, _ = R
            D2 = 2*(a.bit_count()+b.bit_count())+r+s
            projected = [(x & a, y & b, z)
                         for (x, y), z in zip(inputs, bits)]
            N = len(set(projected))
            assert N**4 >= 1 << (2*D2+int(p or q))
            # An observed point for each hidden petal is also in the
            # opposite core. Include one common core point and one
            # outside point for each exterior core flag.
            for il, ir in product(range(2), repeat=2):
                u = len({(v, h if y else x & h, j if x else y & j,
                          bool(x | y), bool(x and il), bool(y and ir))
                         for (x, y), v in zip(inputs, projected)})
                lifts(L, R, il, ir, u, N, D2)
                lifts(R, L, ir, il, u, N, D2)
                count += 1
    return count


if __name__ == "__main__":
    constants()
    print("Constants and private-marker obstruction passed")
    for n in range(2, 5):
        print("Ground size", n, "core, petal partition and family cases", traces(n))
    for m in range(1, 4):
        for n in range(1, 4):
            print("Graph sides", m, n, "cases including flags", graphs(m, n))
    print("PASS")
