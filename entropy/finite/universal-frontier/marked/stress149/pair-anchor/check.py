"""Check saved verdicts and enumerate all pair types under the physical star symmetries."""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb, factorial, prod
import gzip
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def type_of(mask):
    blocks = tuple(sorted((mask & 3, (mask >> 2) & 3)))
    return blocks, (mask >> 4).bit_count()


def pair_key(a, b):
    def ordered(s, t):
        dimers = tuple(sorted(((s >> i) & 3, (t >> i) & 3) for i in (0, 2)))
        inside = ((s & t) >> 4).bit_count()
        left = ((s & ~t) >> 4).bit_count()
        right = ((t & ~s) >> 4).bit_count()
        return dimers, (12 - inside - left - right, left, right, inside)
    return ordered(a, b), ordered(b, a)


def pair_orbit_size(a, b):
    forward, reverse = pair_key(a, b)
    dimers, singles = forward
    stabilizer = prod(factorial(s) for s in singles)
    stabilizer *= prod(factorial(k) for k in Counter(dimers).values())
    ways = 2 * factorial(12) // stabilizer
    return ways // 2 if forward == reverse else ways


def excluded(record):
    solves = record["solves"]
    assert solves and len({r["sha256"] for r in solves}) == 1
    assert all(len(r["sha256"]) == 64 and r["threads"] == 1 for r in solves)
    ruled_out = any((r["solver"] == "mosek" and r["status"] == "solsta.prim_infeas_cer"
                     and r["problem_status"] == "prosta.prim_infeas") or
                    (r["solver"] == "copt" and r["status"] == "infeasible") for r in solves)
    assert not ruled_out or not any(r["status"] in ("optimal", "solsta.optimal") for r in solves)
    return ruled_out


def main():
    with gzip.open(HERE / "runs.json.gz", "rt") as stream:
        rows = json.load(stream)
    singles = defaultdict(dict)
    pairs = defaultdict(list)
    for r in rows:
        q = r["count"]
        assert q in range(21, 26)
        if len(r["anchors"]) == 1:
            assert not r["absent"] and q != 24
            s, = r["anchors"]
            assert s not in singles[q]
            singles[q][s] = excluded(r)
        else:
            assert len(r["anchors"]) == 2
            pairs[q].append(r)

    # The previously tested q=24 single-anchor placements are shared.
    previous = json.loads((HERE.parent / "anchor-runs.json").read_text())["cases"]
    for r in previous:
        if not r["absent"]:
            singles[24][r["anchor"]] = excluded(r)

    physical = Counter()
    for selected in combinations(range(16), 4):
        mask = sum(1 << i for i in selected)
        dimers, isolated = type_of(mask)
        if 2 not in dimers and isolated + sum(d != 0 for d in dimers) >= 3:
            physical[dimers, isolated] += 1
    assert sum(physical.values()) == 1157 and len(physical) == 5
    assert len(rows) == 60
    for q in range(21, 26):
        local = singles[q]
        assert len(local) == len(physical) and set(map(type_of, local)) == set(physical)
        absent = {mask for mask, no in local.items() if no}
        available = {type_of(mask) for mask in local if mask not in absent}
        count = sum(physical[t] for t in available)
        seen = set()
        total = 0
        surviving = []
        for r in pairs[q]:
            assert set(r["absent"]) == absent
            a, b = r["anchors"]
            assert a != b and type_of(a) in available and type_of(b) in available
            key = min(pair_key(a, b))
            assert key not in seen
            seen.add(key)
            total += pair_orbit_size(a, b)
            if not excluded(r):
                surviving.append((a,b))
        assert total == comb(count, 2)
        if not surviving:
            assert q >= 2
            print(f"{q} four-sets: {len(available)} single types and no surviving pair type.")
            continue

        # If no pair has two rows touching the dimers, at most one such row
        # can occur. Every other row is a four-subset of twelve isolated points.
        # Intersections of at most one make their internal point pairs disjoint.
        assert all(not ((a & 15) and (b & 15)) for a, b in surviving)
        assert all((a & b).bit_count() <= 1 for a, b in surviving if not ((a | b) & 15))
        can_touch_dimer = any((a | b) & 15 for a, b in surviving)
        upper = comb(12, 2)//comb(4, 2) + int(can_touch_dimer)
        assert q > upper
        print(f"{q} four-sets: {len(surviving)} pair types survive, allowing at most {upper} four-sets.")


if __name__ == "__main__":
    main()
