"""Exact constants for the Gram comparison. Run with python3 -IB check.py."""

from fractions import Fraction as F
from pathlib import Path
import runpy


def main():
    q, epsilon = F(59832370, 10**8), F(25, 10**8)
    previous = Path(__file__).resolve().parent.parent
    runpy.run_path(str(previous / 'tiny.py'))['main'](q, epsilon)
    d = 1 + F(191, 250) + F(11, 500) * (1 + F(17, 20))
    threshold = (1 - q) * (1 + epsilon / d)
    old = F(20083, 50000) * F(360941, 360940)
    if not (threshold > F(4016763556, 10**10) and
            threshold - old > F(15242, 10**9)):
        raise ArithmeticError("threshold")
    print("Frequency threshold", threshold)
    print("Increase", threshold - old)


if __name__ == "__main__":
    main()
