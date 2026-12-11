"""Check the counting identities on every labelled three-point union-closed family with both endpoints."""
from fractions import Fraction
from itertools import product


def frequencies(family, n):
    return [Fraction(sum((a >> j) & 1 for a in family), len(family)) for j in range(n)]


def run():
    total = 0
    for flags in range(1 << 6):
        family = {0, 7} | {a for a in range(1, 7) if flags & (1 << (a-1))}
        if not all((a | b) in family for a, b in product(family, repeat=2)):
            continue
        total += 1
        m = len(family)
        p = frequencies(family, 3)
        square = {a | (b << 3) for a, b in product(family, repeat=2)}
        tagged = square | {v | 64 for v in square if (v & 7) == 7 or v >> 3 == 7}
        size = m*m + 2*m - 1
        assert len(tagged) == size
        expected = [v + (m-1)*(1-v)/size for v in p]
        assert frequencies(tagged, 7) == expected*2 + [Fraction(2*m-1, size)]
        assert all(a | b in tagged for a, b in product(tagged, repeat=2))
        # Exact rational feasible weights for the finite descent inequality.
        # Cnum is m**2 times the covariance matrix.
        d = [sum(a >> i & 1 for a in family) for i in range(3)]
        Cnum = [[m*sum((a >> i & 1)*(a >> j & 1) for a in family)
                 - d[i]*d[j] for j in range(3)] for i in range(3)]
        # A grid suffices for this small census; the proof uses a rational LP.
        weights = next((w for i in range(25) for j in range(25-i)
                        for w in [(i, j, 24-i-j)]
                        if all(2*sum(c*x for c, x in zip(row, w)) >= 24*m
                               for row in Cnum)), None)
        assert weights is not None
        mass = {a: 48-sum(weights[i] for i in range(3) if a >> i & 1)
                for a in family}
        Z = sum(mass.values())
        assert all(p[i]-Fraction(sum(v for a, v in mass.items() if a >> i & 1), Z)
                   >= Fraction(1, 4*m) for i in range(3))
        for i in range(3):
            bit = 1 << i
            subst = {a for a in family if not a & bit}
            subst.update((a ^ bit) | (g << 3) for a in family if a & bit for g in family if g)
            fiber = {a | (b << 3) for a, b in product(family, repeat=2) if (a & bit) == (b & bit)}
            assert all(a | b in subst for a, b in product(subst, repeat=2))
            assert all(a | b in fiber for a, b in product(fiber, repeat=2))
            denom = 1 + (m-2)*p[i]
            assert len(subst) == m*denom
            assert len(fiber) == m*m*(p[i]**2 + (1-p[i])**2)
            ps, pf = frequencies(subst, 6), frequencies(fiber, 6)
            q = p[i]**2/(p[i]**2 + (1-p[i])**2)
            assert pf[i] == q
            for j in range(3):
                assert ps[3+j] == m*p[i]*p[j]/denom
                if i == j:
                    continue
                pair = bit | (1 << j)
                cov = Fraction(sum(a & pair == pair for a in family), m) - p[i]*p[j]
                assert ps[j] == p[j] + (m-2)*cov/denom
                assert pf[j] == p[j] - (p[i]-q)*cov/(p[i]*(1-p[i]))
                lower = {a for a in family if not a & bit and a | bit in family}
                projected = {a & ~bit for a in family}
                assert frequencies(projected, 3)[j] == (m*p[j]-sum(a >> j & 1 for a in lower))/(m-len(lower))
    print(f"Checked closure, substitution, fiber products, tagging, projection and rational descent on {total} families.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    run()
