"""Exact tests for triple-multiplicity.md, including the two equality cases."""
from collections import defaultdict
from fractions import Fraction
from itertools import product, permutations
from math import prod

if not __debug__:
    raise RuntimeError("Run with assertions")


def join(x, y):
    # 0 empty, 1 full, a >= 2 missing only point a.
    return tuple(a if b == 0 or a == b else b if a == 0 else 1
                 for a, b in zip(x, y))


def build(t, q, d, e, equalities):
    # The triple varies only in its middle block. An exterior value 2 is
    # expanded to many distinct partial values after taking all unions.
    n = q if equalities == 0 else t
    h = q if equalities <= 1 else t
    groups = [
        {(1, x, 1, 0, 0, 0) for x in range(1, t+1)},
        {(0, 0, 0, a, 1, 1) for a in (1, 2)},
        {(x, 0, 0, a, 1, 1) for x in range(1, n+1) for a in (1, 2)},
        {(0, x, 0, 1, a, 1) for x in [1]+list(range(t+1, t+q)) for a in (1, 2)},
        {(0, 0, x) + ((a, 1, 1) if equalities == 2 else (1, 1, a))
         for x in range(1, h+1) for a in (1, 2)}
    ]
    F = {(0,)*6}
    for group in groups:
        assert all(join(x, y) in group for x in group for y in group)
        F.update({join(x, y) for x in F for y in group})
    # Thus F is union-closed. The filling test also proves closure of its
    # expansion. Joining two distinct copies fills the corresponding block.
    assert all(x[:i]+(1,)+x[i+1:] in F for x in F
               for i in range(6) if x[i] > 1)
    return {x[:3]+w for x in F
            for w in product(*(range(2, c+1) if v == 2 else [v]
                               for v, c in zip(x[3:], (d, e, e))))}


def test(t, q, d_levels, e_levels, equalities):
    F = build(t, q, d_levels, e_levels, equalities)
    m = len(F)
    assert all(sum(a > 0 for a in x) >= 3 for x in F if any(x))
    assert all(2*sum(x[i] > 0 for x in F) < m for i in range(3))
    by_ext = defaultdict(lambda: [0]*8)
    choices = [dict() for _ in range(3)]
    S = []
    for x in F:
        mask = sum(1 << i for i in range(3) if x[i])
        by_ext[x[3:]][mask] += 1
        if mask == 7 and not any(x[3:]):
            S.append(x)
        if mask.bit_count() == 1:
            i = mask.bit_length()-1
            choices[i][x[i]] = x[:3]+tuple(int(a > 0) for a in x[3:])
    assert len(S) == t
    B = [len({x[:i]+x[i+1:3] for x in S}) for i in range(3)]
    f = list(map(len, choices))
    eq = [i for i in range(3) if f[i] == B[i]]
    assert len(eq) == equalities
    sums = [sum(y[a] for y in by_ext.values()) for a in range(8)]
    d, Z = sums[0], sums[7]
    u = [sums[1 << i] for i in range(3)]
    v = [sums[7 ^ (1 << i)] for i in range(3)]
    assert Z >= t*d
    assert Z >= t + prod(f) and prod(f) >= prod(B) >= t*t
    assert (m-4*t*t-2*t-1)**3 >= 216*t**4
    for i, j, k in permutations(range(3)):
        x, y, z = 1 << i, 1 << j, 1 << k
        E = [a for a in by_ext.values() if a[x]]
        assert d+u[i] >= Z+v[i]+1
        assert u[i] <= f[i]*len(E)
        assert Z >= B[i]*len(E) + (t-B[i])*d
        assert f[i] >= B[i] + int(B[i] < t)
        assert v[i] >= f[j]*f[k]
        assert all(a[y | z] >= a[y]*a[z] for a in by_ext.values())
        assert all(a[7] >= B[i] for a in E)
        if i not in eq:
            continue
        assert d >= t*f[j]*f[k]+1 >= t*t+1
        if t == 1:
            continue
        M = max(Fraction(f[j], B[j]), Fraction(f[k], B[k]))
        assert M*(d-1) >= u[j]+u[k]-v[j]-v[k] >= 2*(t-1)*d+2
        if k in eq:
            w = sum(bool(a[0] or a[x] or a[z]) for a in by_ext.values())
            R = Z-t*w
            assert 0 <= R <= d-1
            assert 2*t*w-u[i]-u[k]+v[i]+v[k] <= 2*(d-1-R)
            assert f[j] > t*t
    outputs = {join(join(a, b), c) for a, b, c in product(
        *(rows.values() for rows in choices))}
    assert len(outputs) == prod(f) and outputs <= F
    partial = sum(all(a > 1 for a in x[:3]) for x in outputs)
    assert partial == prod(n-1 for n in f)
    assert all(max(x[3:]) == 1 and sum(x[3:]) >= 2 for x in outputs)
    assert t == 1 and d > 1 or partial >= t*t
    print("t", t, "equalities", equalities, "d", d, "m", m,
          "f", f, "b", B, "all three partial", partial)


def arithmetic():
    # The pointwise inequality in the contradiction for two equalities.
    count = 0
    for t in range(2, 11):
        for x, y in product(range(t+1), repeat=2):
            for z in range(t*t+1):
                assert z-x*y <= z*(x+y)-t*t+t*(2*t-x-y)
                count += 1
    print("pointwise tests in the two-equality argument", count)


if __name__ == "__main__":
    arithmetic()
    test(2, 14, 500, 500, 0)
    for t in (1, 2):
        test(t, 6*t+6, 3000, 580, 1)
    for t in range(1, 5):
        test(t, 2*t*(t+1), 2000, 1000, 2)
