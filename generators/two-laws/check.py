"""Replay every certificate and check the tables and regular parameter ranges."""

import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CHECKS = (
    ("audit.py", None),
    ("counting/check_counts.py", None),
    ("prediction/verify.py", "proof"),
    ("prediction/linear.py", "linear"),
    ("prediction/fiber_check.py", "fiber"),
)


def read_table(note):
    lines = (ROOT / "prediction" / (note + ".md")).read_text().splitlines()
    return [
        re.sub(r"\s+", "", line).strip("|").replace("≥", ">=").split("|")
        for line in lines if re.match(r"^\|\s*\d", line)
    ]


def verify_table(note, output):
    rows = read_table(note)
    actual = [line.split() for line in output.splitlines()[1:]]
    if note == "linear":
        # The verifier pads one-digit sizes after the relation symbol.
        for row in actual:
            if len(row) == 7:
                row[1:3] = [row[1] + row[2]]
            row[1] = row[1].lstrip("=")
    assert len(actual) == len(rows) > 0, note
    for a, b in zip(actual, rows):
        assert a == b, (note, a, b)


def regular_certificates():
    """Index the Chapter III tails and the isolated cases in Chapters III and VI."""
    tails = {}
    cases = {}
    for note in ("linear", "fiber"):
        for degree, size, *_, bound in read_table(note):
            d, k = int(degree), int(size.removeprefix(">="))
            assert Fraction(bound) >= Fraction(1, 2)
            if size.startswith(">="):
                assert note == "linear" and d not in tails
                tails[d] = k
            else:
                assert (k, d) not in cases
                cases[k, d] = note
    return tails, cases


def verify_coverage():
    # Chapter V covers k <= 8 and d <= 3. For each remaining d through 11,
    # check every k below its infinite tail against the two entropy tables.
    tails, cases = regular_certificates()
    for degree in range(4, 12):
        assert degree in tails, degree
        for size in range(9, tails[degree]):
            assert (size, degree) in cases, (size, degree)
    assert {(11, 12), (12, 12), (13, 13)} <= cases.keys()


def main():
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    for name, note in CHECKS:
        print(name, flush=True)
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / name)], cwd=ROOT,
            check=True, text=True, stdout=subprocess.PIPE,
        )
        print(result.stdout, end="")
        if note:
            verify_table(note, result.stdout)
    verify_coverage()
    print("All checks passed. The printed bounds agree with the three tables.")


if __name__ == "__main__":
    main()
