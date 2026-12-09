#!/usr/bin/env python3
"""Exact finite checks for the union-algebra and marked-action reductions.

Enumerates every family on [4] containing empty and tests union closure.
This is a check of algebraic identities, not a proof of Frankl in general.
Uses only Python's standard library and integer arithmetic.
"""
import json
from pathlib import Path


def union_all(items):
    out = 0
    for item in items:
        out |= item
    return out


def check_family(F, n):
    # Increasing numeric order is a linear extension of inclusion.
    M = len(F)
    Z = [[int(A & C == A) for A in F] for C in F]
    # Lower triangular, unit diagonal, over the integers (hence all fields).
    assert all(Z[i][i] == 1 for i in range(M))
    assert all(not Z[i][j] for i in range(M) for j in range(i+1, M))
    inverse = [[0]*M for _ in range(M)]
    for i in range(M):
        inverse[i][i] = 1
        for j in range(i):
            inverse[i][j] = -sum(Z[i][k]*inverse[k][j] for k in range(j, i))
    assert all(sum(Z[i][k]*inverse[k][j] for k in range(M)) == (i == j)
               for i in range(M) for j in range(M))
    # Multiplicativity: zeta(e_A e_B) = zeta(e_A) zeta(e_B).
    for A in F:
        for B in F:
            assert A | B in F
            for C in F:
                assert int((A | B) & C == (A | B)) == int(A & C == A)*int(B & C == B)
    failures = []
    actions = 0
    for x in range(n):
        if not any(A >> x & 1 for A in F):
            continue
        G = [A for A in F if not A >> x & 1]
        top = union_all(G)
        assert top in F
        assert G == [A for A in F if A & top == A]
        pi = {B: union_all(A for A in G if A & B == A) for B in F}
        assert all(C in G for C in pi.values())
        assert all(pi[A] == A for A in G)
        multiplicities = {C: sum(pi[B] == C for B in F) for C in G}
        assert sum(multiplicities.values()) == M
        assert min(multiplicities.values()) >= 1
        # Restriction of each character of F to G is the character indexed
        # by pi(B). This proves the claimed action-tensor block decomposition.
        for A in G:
            for B in F:
                assert (A & B == A) == (A & pi[B] == A)
        # Uniform union transition: characters have eigenvalue ideal_size/M.
        for C in F:
            ideal = [A for A in F if A & C == A]
            for B in F:
                lhs = sum(int(((A | B) & C) == (A | B)) for A in F)
                rhs = len(ideal)*int(B & C == B)
                assert lhs == rhs
        d = M-len(G)
        if 2*d < M:
            for C in G:
                for D in G:
                    if C != D and C & D == C and multiplicities[C] > multiplicities[D]:
                        failures.append({'family': F, 'coordinate': x, 'frequency': d,
                                         'M': M, 'section': G,
                                         'fibres': {str(A):multiplicities[A] for A in G},
                                         'C':C, 'D':D})
        actions += 1
    return actions, failures


def main():
    families = 0
    actions = 0
    smallest = None
    for mask in range(1, 1 << 16, 2):
        F = [A for A in range(16) if mask >> A & 1]
        if not all(mask >> (A | B) & 1 for A in F for B in F):
            continue
        num, failures = check_family(F, 4)
        families += 1
        actions += num
        for f in failures:
            if smallest is None or (f['M'], f['family'], f['coordinate']) < (smallest['M'], smallest['family'], smallest['coordinate']):
                smallest = f
    report = {'all_checks_passed':True, 'enumeration':'all union-closed subfamilies of 2^[4] containing empty',
              'families':families, 'coordinate_actions':actions,
              'rare_coordinate_increasing_fibre_claim_counterexample':smallest,
              'scope':'finite checks of the proved identities; no general Frankl conclusion'}
    Path(__file__).with_name('bridge_checks.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
