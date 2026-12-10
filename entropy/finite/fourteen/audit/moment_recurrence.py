"""Replay the triple-branch moment bound with a second signed pair count.

The recurrence counts signed ordered pairs of subsets by their two sizes and
intersection size. The rest of the proof replay uses the pinned upstream module.
"""

import argparse
import importlib.util
from collections import Counter
from functools import cache
from pathlib import Path


@cache
def polynomial(n, j):
    """Coefficients of (xy(z-1))^j (1+x+y+xyz)^(n-2j)."""
    if not 0 <= 2 * j <= n:
        raise ValueError((n, j))

    coefficients = Counter({(0, 0, 0): 1})
    for _ in range(j):
        updated = Counter()
        for (x, y, z), weight in coefficients.items():
            updated[x + 1, y + 1, z + 1] += weight
            updated[x + 1, y + 1, z] -= weight
        coefficients = updated

    for _ in range(n - 2 * j):
        updated = Counter()
        for (x, y, z), weight in coefficients.items():
            updated[x, y, z] += weight
            updated[x + 1, y, z] += weight
            updated[x, y + 1, z] += weight
            updated[x + 1, y + 1, z + 1] += weight
        coefficients = updated

    return coefficients


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("proof_dir", type=Path, help="extracted 14点 directory")
    args = parser.parse_args()
    path = args.proof_dir.resolve() / "audit_moment_bounds.py"
    spec = importlib.util.spec_from_file_location("upstream_moments", path)
    upstream = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(upstream)
    original = upstream.signed
    seen = set()

    def checked_coefficient(n, j, x, y, z):
        value = polynomial(n, j)[x, y, z]
        expected = original(n, j, x, y, z)
        if value != expected:
            raise ValueError(f"{(n, j, x, y, z)}: recurrence {value}, upstream {expected}")
        seen.add((n, j, x, y, z))
        return value

    upstream.signed = checked_coefficient
    upstream.Audit(3, 4).run("all-four-moment-bound.json.gz", 98)
    if len(seen) != 2221:
        raise ValueError(f"Expected 2221 distinct coefficient inputs, found {len(seen)}")
    print(f"All {len(seen)} distinct signed coefficient inputs agree.")


if __name__ == "__main__":
    main()
