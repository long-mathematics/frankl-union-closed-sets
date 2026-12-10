"""Verify the all-orders 16-point exclusions at 149 members and two through four triples."""

from collections import Counter
import gzip
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("base_orbit_verification", HERE.parents[1] / "size137/check.py")
orbit = module_from_spec(spec)
spec.loader.exec_module(orbit)
fixed = orbit.fixed

# Columns count the singleton, doubleton and complete traces on one triple.
NORMALS = ((-1, 0, 0), (0, -1, 0), (0, 1, -3), (1, -1, -1), (2, -1, -3))


def audit_trace_rows():
    for family in range(256):
        sets = [s for s in range(8) if family & (1 << s)]
        if sets and 7 not in sets:
            continue
        if any((a | b) not in sets for a in sets for b in sets):
            continue
        counts = [sum(s.bit_count() == h for s in sets) for h in (1, 2, 3)]
        if any(sum(c * v for c, v in zip(counts, vec)) > 0 for vec in NORMALS):
            raise ValueError("Invalid local trace inequality")


def fibre_row(points, triples, tag):
    """Sum a trace inequality for a focal triple over the other triples' profile."""
    _, *data = tag
    if len(data) != 6 or any(type(x) is not int for x in data):
        raise ValueError("Invalid trace row labels")
    c, outside, idx = data[:4], data[4], data[5]
    if min(c) < 0 or sum(c) != triples - 1 or not 0 <= outside <= points - 3 * triples:
        raise ValueError("Invalid exterior profile")
    if not 0 <= idx < len(NORMALS):
        raise ValueError("Unknown trace normal")
    terms = []
    for h, weight in enumerate(NORMALS[idx], start=1):
        if not weight:
            continue
        profile = list(c)
        profile[h] += 1
        size = outside + sum(i * value for i, value in enumerate(profile))
        # No one- or two-sets. At rank three only the given triples are present.
        if size < 3 or (size == 3 and profile[3] != 1):
            continue
        coefficient = weight * profile[h]
        terms.append((("mark-profile", *profile, outside), coefficient))
        if size <= points - 2:
            terms.append((("profile", *profile, outside), coefficient))
    return terms, 0


def verify(points, members, triples, prices):
    residual = members - points - 2
    rows = fixed.model(points, members, triples, ())
    orbit.orbits.add_orbit_rows(rows, fixed.rank, triples, points=points)
    combined = Counter()
    rhs = 0
    for tag, price in prices:
        if type(price) is not int or price <= 0:
            raise ValueError("Expected a positive integer multiplier")
        if tag[0] == "triple-fibre":
            terms, b = fibre_row(points, triples, tag)
        else:
            terms, b = fixed.inequality(points, rows, tag, residual)
        rhs += b * price
        for key, c in terms:
            combined[key] += c * price
    mass = {
        "y": residual**2,
        "w": (points + 1) * residual,
        "S": points + 1,
        "cube": residual,
        "profile": residual,
        "mark-profile": points + 1,
    }
    low = dict.fromkeys(mass, 0)
    for key, c in combined.items():
        block = "y" if isinstance(key[0], int) else key[0]
        low[block] = min(low[block], c)
    if sum(mass[b] * low[b] for b in mass) <= rhs:
        raise ValueError("Nonpositive separation")


def main():
    audit_trace_rows()
    proofs = json.loads(gzip.decompress((HERE / "certificates.json.gz").read_bytes()))
    if set(proofs) != {"2", "3", "4"}:
        raise ValueError("Expected the two-, three- and four-triple cases")
    for triples in (2, 3, 4):
        prices = proofs[str(triples)]
        verify(16, 149, triples, prices)
        print(
            f"16 points, 149 members, {triples} triples: exact contradiction, "
            f"{len(prices)} positive prices"
        )


if __name__ == "__main__":
    main()
