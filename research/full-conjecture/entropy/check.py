"""Exact finite checks for the entropy and Hamming-distance results."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb, isqrt


def symmetric_move(joint, a, b, weight):
    assert a != b and weight >= 0
    joint[a, a] -= weight
    joint[b, b] -= weight
    joint[a, b] += weight
    joint[b, a] += weight


def margins(joint):
    first, second, output = Counter(), Counter(), Counter()
    movement = 0
    for (a, b), value in joint.items():
        assert value >= 0
        first[a] += value
        second[b] += value
        output[a | b] += value
        movement += (a ^ b).bit_count() * value
    return first, second, output, movement


def punctured(n):
    size = 1 << n
    m = size - 1
    p = Q(1, m)
    d = Q(1, m * size)
    joint = Counter({(a, a): p for a in range(m)})
    for a in range(1, m):
        symmetric_move(joint, 0, a, d / (m - 1))
        b = m ^ a
        if a < b:
            symmetric_move(joint, a, b, d * m / (m - 1))
    first, second, output, movement = margins(joint)
    assert all(first[a] == second[a] == p for a in range(m))
    assert all(output[a] == Q(1, size) for a in range(size))
    assert movement == Q(n, m)

    # Also exercise the actual adjacent-pair perturbation on the same table.
    eta = Q(1, 4 * n * size)
    for a in range(m):
        for i in range(n):
            b = a | (1 << i)
            if a < b < m:
                symmetric_move(joint, a, b, eta)
    first, second, output, new_distance = margins(joint)
    assert all(first[a] == second[a] == p for a in range(m))
    scores = {a: 2 * a.bit_count() - n + (a.bit_count() == n - 1)
              for a in range(m)}
    scores[m] = 0
    assert all(output[a] == Q(1, size) + eta * scores[a] for a in range(size))
    assert sum(scores.values()) == 0
    assert sum(s*s for s in scores.values()) == n * size + n*n - 3*n
    assert new_distance == movement + n * (size - 2) * eta


def escape_example(m):
    low1, low2 = 1, 2
    family = [low1, low2] + [(1 << j) - 1 for j in range(3, m + 1)]
    assert len(family) == m
    assert {a | b for a in family for b in family} - set(family) == {3}
    joint = Counter({(a, a): Q(1, m) for a in family})
    symmetric_move(joint, low1, low2, Q(1, 3*m))
    first, second, output, _ = margins(joint)
    assert all(first[a] == second[a] == Q(1, m) for a in family)
    assert all(output[a] == Q(2, 3*m) for a in (1, 2, 3))
    assert all(output[a] == Q(1, m) for a in family[2:])


def enclose(x, upper=False, places=6):
    scale = 10**places
    lo = -(-x.numerator * scale // x.denominator) if upper else x.numerator * scale // x.denominator
    return f"{lo // scale}.{lo % scale:0{places}d}" if lo >= 0 else f"-{abs(lo) // scale}.{abs(lo) % scale:0{places}d}"


def curve(n, x):
    size = 1 << n
    scale = 10**12
    # alpha approximates x*sqrt(2/(n*N))/(1-2/N) from below.
    radical = Q(isqrt(2 * scale**2 // (n * size)), scale)
    alpha = x * radical / (1 - Q(2, size))
    a = alpha * n
    assert a < Q(1, 2)
    second_moment = Q(n * size + n*n - 3*n, size)
    upper_divergence = alpha**2 * second_moment / (2 * (1-a))
    lower_gain = 1 - size * upper_divergence
    delta = n * (1 - Q(2, size)) * alpha
    upper_gain = Q(size, size-1) - size * delta**2 / (2*n)
    assert lower_gain <= upper_gain
    if x == Q(3, 4):
        assert lower_gain > 0
    else:
        assert upper_gain < 0
    return enclose(lower_gain), enclose(upper_gain, upper=True)


def interval_mask(n, start, length):
    return sum(1 << ((start + j) % n) for j in range(length))


def structural(n, r):
    b = n // 3
    assert n == 3*b and b > 2*r+2 and r >= 1
    top = (1 << n) - 1
    holes = set()
    for i in range(n):
        holes.add(1 << i)
        holes.add(top ^ interval_mask(n, i, r + 1))
    for shift in range(2*r + 1):
        for j in range(3):
            holes.add(top ^ interval_mask(n, shift + j*b, b))
    for k in range(2, r + 1):
        for indices in combinations(range(n), k):
            mask = sum(1 << i for i in indices)
            holes.update([mask, top ^ mask])
    count = 2*n + 3*(2*r+1) + 2*sum(comb(n,k) for k in range(2,r+1))
    assert len(holes) == count and 0 not in holes and top not in holes
    assert all((top ^ (1 << i)) not in holes for i in range(n))
    assert all(sum(1 for mask in holes if mask >> i & 1) == (count+1)//2
               for i in range(n))
    # Two retained middle-sized sets whose union is an omitted 2b-set.
    h = top ^ interval_mask(n, 0, b)
    a = interval_mask(n, b, b)
    c = interval_mask(n, 2*b, b)
    assert a not in holes and c not in holes and a | c == h and h in holes
    for k in range(1,r+1):
        assert sum(mask.bit_count()==k for mask in holes) == comb(n,k)
    # A middle-sized mask C, its complement, and each neighbor of C
    # belong to this factor. These are the local witnesses for destroying
    # every possible coordinate factorization after taking powers.
    middle = interval_mask(n, 0, b + 2)
    assert middle not in holes and (top ^ middle) not in holes
    assert all((middle ^ (1 << i)) not in holes for i in range(n))
    return count


def all_three_point_families():
    families, vertices = 0, 0
    for mask in range(1<<8):
        family = [a for a in range(8) if mask >> a & 1]
        m = len(family)
        if m < 2 or any(a | b not in family for a in family for b in family):
            continue
        families += 1
        for a in family:
            for b in family:
                if a == b or a & b != a:
                    continue
                vertices += 1
                gap = b.bit_count() - a.bit_count()
                mass = Q(1, m * gap)
                joint = Counter({(c,c): Q(1,m) for c in family})
                symmetric_move(joint, a, b, mass)
                first, second, out, movement = margins(joint)
                assert all(first[c] == second[c] == Q(1,m) for c in family)
                assert movement == Q(2,m)
                assert all(out[c] == Q(1,m) + mass * ((c == b) - (c == a))
                           for c in family)
    return families, vertices


def closed_example():
    family = [7] + list(range(8, 16))
    assert all(a | b in family for a in family for b in family)
    columns = {tuple(a >> i & 1 for a in family) for i in range(4)}
    assert len(columns) == 4
    m = len(family)
    mean = Q(sum(a.bit_count() for a in family), m)
    r = {a: a.bit_count()-mean for a in family}
    v = Counter({a: Q(0) for a in family})
    for a in range(8, 16):
        for i in range(3):
            b = a | (1 << i)
            if a != b:
                v[a] -= Q(1, 2)
                v[b] += Q(1, 2)
    w = {a: r[a] - v[a] for a in family}
    assert all(w[a] >= w[b] for a in family for b in family if a & b == a)
    assert sum(v[a] * w[a] for a in family) == 0
    assert sum(x*x for x in v.values()) / m == Q(2, 3)
    assert sum(x*x for x in r.values()) / m == Q(56, 81)
    q = Q(3, 4)
    joint = Counter({(7,7): Q(1,9)})
    probs = {(0,0): 1-q, (1,1): 1-q, (0,1): q-Q(1,2), (1,0): q-Q(1,2)}
    for a in range(8,16):
        for b in range(8,16):
            mass = Q(8,9)
            for i in range(3):
                mass *= probs[a >> i & 1, b >> i & 1]
            joint[a,b] = mass
    first, second, out, move = margins(joint)
    assert all(first[a] == second[a] == Q(1,9) for a in family)
    assert out[7] == Q(1,9) and move == Q(16,3)*(q-Q(1,2))
    for a in range(8,16):
        j=(a & 7).bit_count()
        assert out[a] == Q(8,9)*q**j*(1-q)**(3-j)
    assert 8*q*q*(1-q) >= 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with normal Python assertions.")
    print("Three-point families and comparable endpoint transfers:", *all_three_point_families())
    closed_example()
    print("Closed example: order-cone variance 2/3, ordinary variance 56/81, optimum q=3/4 passed.")
    for n in range(2, 10):
        punctured(n)
    print("Exact joint distributions, uniform unions and edge perturbations passed for n=2..9.")
    for m in range(2, 21):
        escape_example(m)
    print("Sharp single-missing-union examples passed for m=2..20.")
    print("n  x  N*gain outward lower and upper bounds (6 decimals)")
    for n in (12, 24, 40):
        for x in (Q(3,4), Q(5,4)):
            print(n,x,*curve(n,x))
    for n, r in [(27,3),(48,4),(60,3)]:
        print("structure", n, r, "missing members", structural(n,r))
    print("All checks passed.")
