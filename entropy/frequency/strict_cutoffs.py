#!/usr/bin/env python3
"""Extend the ordinary-family 45% and 40% bounds. Run without Python -O."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from frequency import verify
from symmetric import symm, verify403


# Each interval uses the natural logarithm of the original family cardinality.
# Parameters are (lower endpoint, upper endpoint, tilt, quadratic test pairs).
WEIGHTED_45 = [(13, 15, 8, [(13, 13)])]
WEIGHTED_40 = [(106, 107, 55, [(27, 32)])]
SYMMETRIC_40 = [
    (107, 108, 55, [(26, 31)]),
    (108, 109, 57, [(26, 31)]),
]


def check_intervals(cap, start, intervals, moment_bound):
    for lower, upper, tilt, pairs in intervals:
        assert lower == start and upper > lower
        tests = [
            (a * verify.S * j // 10, b * verify.S * j // 10)
            for a, b in pairs
            for j in (10, 9, 7, 5, 3)
        ]
        verify.check(lower * verify.S, upper * verify.S,
                     cap, tilt * verify.S, tests,
                     residual=False, moment_bound=moment_bound)
        start = upper
    return start


if __name__ == '__main__':
    limit45 = check_intervals(45 * verify.S // 100, 13, WEIGHTED_45, verify.boundQ)
    limit40 = check_intervals(40 * verify.S // 100, 106, WEIGHTED_40, verify.boundQ)
    symm.certify()
    limit40 = check_intervals(40 * verify.S // 100, limit40, SYMMETRIC_40, verify403.boundQ)
    print(f'Strict ordinary-frequency bounds: 45% through ln(m)={limit45}, '
          f'40% through ln(m)={limit40}.')

    # The cap rounds 4/9 upward. These intervals continue the stronger 45% row.
    runner_cap = verify.up(4 * verify.S, 9)
    limit = check_intervals(runner_cap, limit45, [
        (15, 17, 8, [(13, 13)]),
        (17, 18, 9, [(14, 14)]),
    ], verify403.boundQ)
    low, high = verify.ex(limit * verify.S)
    assert low // verify.S == high // verify.S == 65_659_969
    degree = 4 * (low // verify.S) // 9 + 1
    minimum = 5 * degree // 2 + 1
    assert degree == 29_182_209 and minimum == 72_955_523
    assert minimum**5 > 2**(5 + 4 * 31)
    print(f"Maximum frequency >4/9 through ln(m)={limit}. A counterexample with "
          f"runner-up below 40% requires at least {minimum:,} sets and 33 distinct points.")
