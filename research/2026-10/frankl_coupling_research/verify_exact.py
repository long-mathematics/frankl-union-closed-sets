#!/usr/bin/env python3
"""Exact finite checks for the Frankl moonshot research note.

Standard-library only. No floating-point entropy optimization, external solvers,
or assertion-dependent checks. These tests do not prove Frankl's conjecture.

Run: python3 verify_exact.py
"""
from __future__ import annotations

from fractions import Fraction
from itertools import product
from collections import Counter
from pathlib import Path
import json


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def subset(a: int, b: int) -> bool:
    return (a | b) == b


def is_union_closed(family: set[int]) -> bool:
    return all((a | b) in family for a in family for b in family)


def check_zero_gain_algebra(n: int = 3) -> int:
    """Check the algebraic equivalence in the zero-gain classification.

    This does NOT numerically optimize entropy; the analytic theorem is proved
    in the accompanying note. Integer masses 0,1,2 are checked exhaustively.
    """
    count = 0
    for masses in product(range(3), repeat=1 << n):
        support = {a for a, mass in enumerate(masses) if mass}
        if not support:
            continue
        pair_inequalities = all(
            masses[a | b] ** 2 >= masses[a] * masses[b]
            for a in support for b in support
        )
        order_condition = is_union_closed(support) and all(
            masses[a] <= masses[b]
            for a in support for b in support if subset(a, b)
        )
        require(pair_inequalities == order_condition,
                f"Algebraic characterization mismatch: {masses}")
        count += 1
    return count


def check_uniform_swap() -> dict[str, str]:
    family = {0, 1, 2, 4}
    m = len(family)
    a, b = 1, 2
    require((a | b) not in family, "Example must have a missing union")
    coupling = {(x, x): Fraction(1, m) for x in family}
    epsilon = Fraction(1, 2 * m)
    coupling[a, a] -= epsilon
    coupling[b, b] -= epsilon
    coupling[a, b] = epsilon
    coupling[b, a] = epsilon
    output: Counter[int] = Counter()
    for x in family:
        require(sum(v for (u, _), v in coupling.items() if u == x) == Fraction(1, m),
                "Wrong first marginal")
        require(sum(v for (_, u), v in coupling.items() if u == x) == Fraction(1, m),
                "Wrong second marginal")
    for (x, y), mass in coupling.items():
        output[x | y] += mass
    require(output[a] == epsilon and output[b] == epsilon,
            "Wrong retained masses")
    require(output[a | b] == Fraction(1, m), "Wrong new union mass")
    # The analytic entropy difference is exactly log(2)/m.
    return {str(x): str(v) for x, v in sorted(output.items())}


def check_lift(n: int, weights: dict[int, int], r: int) -> dict[str, object]:
    family = set(weights)
    require(is_union_closed(family), "Input family is not union-closed")
    require(min(weights.values()) == 1, "Minimum weight must be one")
    require(all(isinstance(w, int) and w > 0 for w in weights.values()),
            "This finite verifier expects positive integer weights")
    require(all(weights[a] <= weights[b] for a in family for b in family if subset(a, b)),
            "Weights are not inclusion-increasing")
    rows = []
    original_bits = n * r
    lifted: set[int] = set()
    for base in product(sorted(family), repeat=r):
        weight = 1
        packed = 0
        for j, a in enumerate(base):
            weight *= weights[a]
            packed |= a << (j * n)
        k = weight.bit_length() - 1  # exactly floor(log_2(weight))
        fiber_size = 1 << k
        rows.append((base, weight, k, fiber_size))
        for s in range(fiber_size):
            lifted.add(packed | (s << original_bits))
    total = sum(row[3] for row in rows)
    ideal_total = sum(weights.values()) ** r
    require(len(lifted) == total, "Fibers overlap")
    require(is_union_closed(lifted), "Lifted family is not union-closed")
    kmax = max(row[2] for row in rows)
    for base, weight, k, size in rows:
        ratio = Fraction(size * ideal_total, total * weight)
        require(Fraction(1, 2) <= ratio <= 2, "Likelihood ratio bound failed")
    frequencies = [Fraction(sum((a >> i) & 1 for a in lifted), total)
                   for i in range(original_bits + kmax)]
    z = sum(weights.values())
    old_frequencies = [Fraction(sum(w for a, w in weights.items() if (a >> i) & 1), z)
                       for i in range(n)]
    for i, p in enumerate(old_frequencies):
        block_frequencies = [frequencies[j * n + i] for j in range(r)]
        require(len(set(block_frequencies)) == 1, "Block exchangeability failed")
        error = abs(block_frequencies[0] - p)
        require(r * error * error <= 1, "The 1/sqrt(r) error bound failed")
    for ell in range(1, kmax + 1):
        active_mass = Fraction(sum(size for _, _, k, size in rows if k >= ell), total)
        actual = frequencies[original_bits + ell - 1]
        require(actual == active_mass / 2, "Auxiliary marginal formula failed")
        require(actual < Fraction(1, 2), "Auxiliary coordinate is not strictly rare")
    return {
        "n": n, "r": r, "weights": weights,
        "lifted_family_size": total, "auxiliary_coordinates": kmax,
        "input_marginals": [str(p) for p in old_frequencies],
        "one_original_block_marginals": [str(p) for p in frequencies[:n]],
        "auxiliary_marginals": [str(p) for p in frequencies[original_bits:]],
    }


HALL_FAMILY = {7,14,15,17,19,23,27,31,44,46,47,49,51,53,55,56,57,59,60,61,62,63}
HALL_WITNESSES = [
    ({44,46,60,62}, {47,61,63}),
    ({56,57,60,61}, {59,62,63}),
    ({17,19,27,49,51,57,59}, {23,31,53,55,61,63}),
    ({17,19,23,49,51,53,55}, {27,31,57,59,61,63}),
    ({14,15,46,47}, {31,62,63}),
    ({7,15,23,31}, {47,55,63}),
]


def check_hall_obstruction() -> dict[str, object]:
    require(is_union_closed(HALL_FAMILY), "Hall example is not union-closed")
    for i, (left, right) in enumerate(HALL_WITNESSES):
        require(left <= HALL_FAMILY and right <= HALL_FAMILY, "Witness outside family")
        require(all(not ((a >> i) & 1) for a in left), "Left witness contains coordinate")
        neighbors = {b for b in HALL_FAMILY if ((b >> i) & 1)
                     and any(subset(a, b) for a in left)}
        require(neighbors == right, "Incorrect Hall neighborhood")
        require(len(left) > len(right), "Witness is not Hall-deficient")
    return {
        "family_bitmasks": sorted(HALL_FAMILY),
        "coordinate_counts": [sum((a >> i) & 1 for a in HALL_FAMILY) for i in range(6)],
        "Hall_deficiencies": [len(a) - len(b) for a, b in HALL_WITNESSES],
    }


def main() -> None:
    # h(1/3) > (9/10) log(2) is equivalent to 3^30 > 2^47.
    require(3**30 > 2**47, "One-letter obstruction inequality failed")
    result = {
        "scope": "Exact finite checks of auxiliary constructions; not a proof of Frankl.",
        "zero_gain_algebra_vectors_checked": check_zero_gain_algebra(),
        "uniform_swap_output": check_uniform_swap(),
        "dyadic_lift_examples": [
            check_lift(2, {0: 1, 1: 2, 3: 3}, 3),
            check_lift(3, {0: 1, 3: 1, 5: 2, 7: 3}, 3),
            check_lift(3, {0: 1, 1: 2, 2: 2, 3: 3, 7: 5}, 2),
        ],
        "one_letter_integer_inequality": {"left_3_power_30": 3**30, "right_2_power_47": 2**47},
        "Hall_obstruction": check_hall_obstruction(),
        "status": "All exact finite checks passed",
    }
    path = Path(__file__).with_name("exact_checks.json")
    path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
