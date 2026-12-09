#!/usr/bin/env python3
"""Exact benchmark certificates and independent primal/dual capacity checks.

The logarithm certificates use only Fraction arithmetic.  The optional
numerical primal/dual checks require NumPy/SciPy and are diagnostic rather
than proof certificates.  No numerical optimization is used for the scalar
1% theorem or the finite 100-coordinate layer example.
"""
from fractions import Fraction as F
from math import comb, factorial


def log_bounds(x, terms=60):
    x = F(x)
    assert x > 0
    if x < 1:
        lo, hi = log_bounds(1 / x, terms)
        return -hi, -lo
    # Range-reduce even enormous binomial/factorial ratios, then round the
    # mantissa outward to small dyadics before taking any series powers.
    k = max(0, x.numerator.bit_length() - x.denominator.bit_length())
    x /= 1 << k
    if x < 1:
        x *= 2
        k -= 1
    assert 1 <= x <= 2
    precision = 100
    mantissa_floor, remainder = divmod(x.numerator << precision, x.denominator)
    mantissa_lo = F(mantissa_floor, 1 << precision)
    mantissa_hi = F(mantissa_floor + bool(remainder), 1 << precision)

    def series(y):
        z = (y - 1) / (y + 1)
        power, value = z, F(0)
        for j in range(terms):
            value += 2 * power / (2 * j + 1)
            power *= z * z
        tail = 2 * power / ((2 * terms + 1) * (1 - z * z))
        return value, value + tail

    a, _ = series(mantissa_lo)
    _, b = series(mantissa_hi)
    c, d = series(F(2))
    return a + k * c, b + k * d


def entropy_bounds(probabilities):
    lo, hi = F(0), F(0)
    assert sum(probabilities) == 1
    for p in probabilities:
        assert p >= 0
        if p:
            a, b = log_bounds(p)
            lo -= p * b
            hi -= p * a
    return lo, hi


def scalar_certificates():
    p = F(4001, 10000)
    a = F(23, 50)
    joint = [a, 1 - p - a, 1 - p - a, a + 2 * p - 1]
    hp_lo, hp_hi = entropy_bounds([p, 1 - p])
    ho_lo, ho_hi = entropy_bounds([a, 1 - a])
    hj_lo, hj_hi = entropy_bounds(joint)
    l2_lo, l2_hi = log_bounds(2)
    g_lo = ho_lo + hj_lo / 10 - 6 * hp_hi / 5
    g_hi = ho_hi + hj_hi / 10 - 6 * hp_lo / 5

    # High range: g(p) decreases on [0.3,p*]; its endpoint beats .01 log 2.
    assert F(5999, 4001) ** 6 > 4
    assert g_lo > l2_hi / 100

    # Middle range [0.27,0.3]: H(joint) >= H(output).
    hm_lo, hm_hi = entropy_bounds([F(3, 10), F(7, 10)])
    middle_lo = 11 * ho_lo / 10 - 6 * hm_hi / 5
    assert middle_lo > l2_hi / 100

    # Low range [0,0.27]: independent union and Chase--Lovett.
    phi_lower = F(1618033, 10**6)
    assert phi_lower * phi_lower - phi_lower - 1 < 0
    assert phi_lower * F(73, 100) - 1 > F(1, 100)
    print("Exact scalar certificates passed.")
    print("  endpoint gain interval:", float(g_lo), float(g_hi))
    print("  surplus over .01 log(2) >", float(g_lo - l2_hi / 100))


def finite_layer_certificate():
    for m, r, s, lower_target in [(100, 40, 54, F(3, 5)),
                                  (10000, 4001, 5400, F(80))]:
        parent = comb(m, r)
        output = comb(m, s)
        counts = [m - s, s - r, s - r, 2 * r - s]
        denominator = 1
        for c in counts:
            denominator *= factorial(c)
        edges, remainder = divmod(factorial(m), denominator)
        assert remainder == 0
        assert edges % parent == 0 and edges % output == 0
        hp_lo, hp_hi = log_bounds(parent)
        ho_lo, ho_hi = log_bounds(output)
        hj_lo, hj_hi = log_bounds(edges)
        gain_lo = ho_lo + hj_lo / 10 - 6 * hp_hi / 5
        gain_hi = ho_hi + hj_hi / 10 - 6 * hp_lo / 5
        assert gain_lo > lower_target
        scale = 10**12
        floor = gain_lo.numerator * scale // gain_lo.denominator
        ceiling = -((-gain_hi.numerator * scale) // gain_hi.denominator)
        format_endpoint = lambda z: f"{z // scale}.{z % scale:012d}"
        print(f"Exact uniform-layer certificate passed: n={m},r={r},union size={s}.")
        print("  rigorous enclosing decimal interval:",
              format_endpoint(floor), format_endpoint(ceiling))


def diagonalization_checks():
    checked = 0
    for mask in range(1, 1 << 8):
        states = [a for a in range(8) if mask >> a & 1]
        if any(not (mask >> (a | b) & 1) for a in states for b in states):
            continue
        states.sort(key=lambda a: (a.bit_count(), a))
        n = len(states)
        zeta = [[int(a & d == a) for a in states] for d in states]
        assert all(zeta[i][i] == 1 for i in range(n))
        assert all(zeta[i][j] == 0 for i in range(n) for j in range(i + 1, n))
        for d in states:
            for a in states:
                for b in states:
                    assert int((a | b) & d == (a | b)) == int(a & d == a) * int(b & d == b)
        checked += 1
    print("Exact zeta-character checks passed on", checked, "nonempty union-closed supports in 2^[3].")


def numerical_capacities():
    try:
        import numpy as np
        from scipy.optimize import minimize
        from scipy.special import logsumexp
    except ImportError:
        print("NumPy/SciPy unavailable: skipped independent numerical diagnostics.")
        return

    lam = .1
    theta = lam / (1 + lam)

    def check(states):
        n = len(states)
        index = {a: j for j, a in enumerate(states)}
        outputs = np.array([index[a | b] for a in states for b in states])
        groups = [np.flatnonzero(outputs == c) for c in range(n)]
        uniform = np.full(n * n, 1 / (n * n))

        # Primal: unrestricted n-by-n transport matrix, not the dual's symmetry reduction.
        constraints = []
        for i in range(n):
            row = np.zeros(n * n)
            row[i*n:(i+1)*n] = 1
            constraints.append(row)
        for j in range(n - 1):
            row = np.zeros(n * n)
            row[j::n] = 1
            constraints.append(row)
        matrix = np.stack(constraints)
        target = np.full(2*n - 1, 1/n)

        def primal_value(p):
            q = np.bincount(outputs, weights=p, minlength=n)
            hq = -np.sum(q * np.log(np.maximum(q, 1e-300)))
            hp = -np.sum(p * np.log(np.maximum(p, 1e-300)))
            return hq + lam * hp

        def primal_jac(p):
            q = np.bincount(outputs, weights=p, minlength=n)
            return -(1 + np.log(np.maximum(q[outputs], 1e-300))) - lam * (1 + np.log(np.maximum(p, 1e-300)))

        rp = minimize(lambda p: -primal_value(p), uniform,
                      jac=lambda p: -primal_jac(p), method="SLSQP",
                      constraints={"type":"eq", "fun":lambda p: matrix @ p - target,
                                   "jac":lambda p: matrix},
                      bounds=[(0, None)] * (n*n),
                      options={"ftol":1e-13, "maxiter":3000})
        assert rp.success, rp.message
        assert np.max(np.abs(matrix @ rp.x - target)) < 1e-8

        # Dual: log x=log y by symmetry/convexity, last log-weight fixed to zero.
        def dual(variables, grad=False):
            u = np.r_[variables, 0.]
            pair = (u[:, None] + u[None, :]).ravel()
            log_s = np.array([logsumexp(pair[g]) for g in groups])
            log_z = logsumexp(theta * log_s)
            value = (1 + lam) * log_z - 2 * lam * np.mean(u)
            q = np.exp(theta * log_s - log_z)
            p = q[outputs] * np.exp(pair - log_s[outputs])
            gradient = 2 * lam * (p.reshape(n, n).sum(axis=1) - 1/n)
            return (value, gradient[:-1]) if grad else value

        rd = minimize(lambda u: dual(u, True), np.zeros(n - 1), jac=True,
                      method="BFGS", options={"gtol":1e-11, "maxiter":3000})
        primal = primal_value(rp.x)
        dual_value = dual(rd.x)
        assert abs(primal - dual_value) < 2e-8, (primal, dual_value, rd.message)
        log_cap = dual_value / (1 + lam)
        gap = primal - (1 + 2*lam) * np.log(n)
        return log_cap, gap, abs(primal - dual_value)

    base = check([0, 1])
    cube = check([0, 1, 2, 3])
    chain = check([0, 1, 3, 7])
    assert abs(cube[0] - 2 * base[0]) < 2e-8
    assert abs(cube[1] - 2 * base[1]) < 2e-8
    print("Independent numerical primal/dual diagnostics passed:")
    for name, data in [("two-point cube", base), ("four-point cube", cube), ("four-point chain", chain)]:
        print(" ", name, "log capacity=", data[0], "gain=", data[1], "duality residual=", data[2])
    print("  cube product identity checked independently.")


if __name__ == "__main__":
    diagonalization_checks()
    scalar_certificates()
    finite_layer_certificate()
    numerical_capacities()
