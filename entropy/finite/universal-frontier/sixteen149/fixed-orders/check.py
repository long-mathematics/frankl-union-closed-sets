"""Check that the recorded model exclusions exhaust each four-set count and placement."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, groupby
import gzip
import json
from pathlib import Path
import tempfile

from model import ORDERS, export, placements

HERE = Path(__file__).resolve().parent
EXPECTED = set(range(208, 224)) | {225}


def physical(parts):
    """Enumerate the actual four-subsets, then identify their column-order orbits."""
    counts = Counter()
    for subset in combinations(range(16), 4):
        mask = sum(1 << v for v in subset)
        offset = canonical = components = 0
        for size, group in groupby(parts):
            copies = len(tuple(group))
            states = [(mask >> (offset + size*j)) & ((1 << size)-1) for j in range(copies)]
            if any(s and not s & 1 for s in states):
                break
            states = sorted(s.bit_count() for s in states)
            for j, state in enumerate(states):
                canonical |= ((1 << state)-1) << (offset + size*j)
                components += bool(state)
            offset += size*copies
        else:
            if components >= 3:
                counts[canonical] += 1
    return counts


def excluded(s):
    return (s["solver"] == "copt" and s["status"] == "infeasible") or (
        s["solver"] == "mosek" and s["status"] == "solsta.prim_infeas_cer"
        and s["problem_status"] == "prosta.prim_infeas")


def cover(q, rows, eligible):
    absent = set()
    while True:
        previous = len(absent)
        for row in rows:
            lo, hi = row["counts"]
            if lo <= q <= hi and set(row["absent"]) <= absent:
                if row["anchor"] is None:
                    return True
                absent.add(row["anchor"])
        if q > 0 and absent == eligible:
            return True
        if previous == len(absent):
            return False


def check(rebuild=False):
    rows = json.loads(gzip.decompress((HERE/"runs.json.gz").read_bytes()))
    by_order = defaultdict(list)
    with tempfile.TemporaryDirectory() as dest:
        for r in rows:
            index = r["order"]
            lo, hi = r["counts"]
            anchor, absent = r["anchor"], set(r["absent"])
            assert index in EXPECTED and 0 <= lo <= hi <= 131
            eligible = placements(ORDERS[index]).keys()
            assert absent <= eligible and (anchor is None or anchor in eligible - absent)
            solvers = r["solvers"]
            assert any(excluded(s) for s in solvers)
            assert all(s["threads"] == 1 and s["status"] not in ("optimal", "solsta.optimal") for s in solvers)
            digests = {s["sha256"] for s in solvers}
            assert len(digests) == 1 and len(next(iter(digests))) == 64
            if rebuild:
                path = Path(dest)/"model.cbf"
                export(path, index, lo, hi, anchor, absent)
                assert sha256(path.read_bytes()).hexdigest() in digests, r
            by_order[index].append(r)
    assert set(by_order) == EXPECTED
    for index, selected in sorted(by_order.items()):
        candidates = physical(ORDERS[index])
        assert candidates == placements(ORDERS[index])
        assert all(cover(q, selected, set(candidates)) for q in range(132))
        print(f"Order {index}: all 132 integer counts covered ({len(selected)} solver inputs).")
    print(f"Verified {len(rows)} numerical records for {len(by_order)} orders.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="regenerate every CBF and check SHA-256")
    check(parser.parse_args().rebuild)
