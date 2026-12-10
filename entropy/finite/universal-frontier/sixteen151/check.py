"""Verify the new 143-, 145- and 147-member exclusions on sixteen points."""
import argparse
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "sixteen149"


def verify(rebuild, previous, compact=False):
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    flags = ["--rebuild"] if rebuild else []
    if previous:
        # The earlier programs check the 141- and 149-member cases and the
        # local catalogues used in both the 149-member and current models.
        steps = [(HERE.parent / "grouped-cones/sixteen141/check.py", flags),
                 (PREVIOUS / "check.py", flags)]
    else:
        steps = [(PREVIOUS / "check_facets.py", []),
                 (PREVIOUS / "one-triple/output_profiles.py", [])]
    if compact:
        steps.extend([(HERE / "check_zero.py", [*flags, "--packing"]),
                      (HERE / "one-triple/disjoint-cube/check.py", []),
                      (HERE / "structure/transfer.py", ["--four-lists"])])
    else:
        steps.extend([(HERE / "check_zero.py", flags),
                      (HERE / "one-triple/check.py", flags),
                      (HERE / "multiple/check.py", [])])
    for path, options in steps:
        subprocess.run([sys.executable, "-B", path, *options], check=True)
    print("All eighteen size and triple-count cases at 143, 145 and 147 members passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="reconstruct the archived conic inputs with MOSEK Fusion")
    parser.add_argument("--previous", action="store_true", help="also replay the earlier 141- and 149-member exclusions")
    parser.add_argument("--compact", action="store_true", help="use integer packing, the exact cube proof and four common price lists")
    args = parser.parse_args()
    verify(args.rebuild, args.previous, args.compact)
