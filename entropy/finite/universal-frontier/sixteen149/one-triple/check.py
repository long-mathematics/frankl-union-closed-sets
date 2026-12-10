"""Verify order coverage, exact zero substitutions, solver statuses, and optional input hashes."""
import argparse
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path
import tempfile

from model import HERE, ORDERS, export, ineqs, rank
from output_profiles import hull_rows
from avoidance import rows as avoidance_rows


def zero_contradiction(source):
    equations = []
    for terms, rhs in source:
        terms_by_key = Counter()
        for key, coefficient in terms:
            terms_by_key[key] += coefficient
        equations.append(({k:v for k,v in terms_by_key.items() if v}, rhs))
    zeros = set()
    while True:
        forced = set()
        for terms, rhs in equations:
            live = {k:v for k,v in terms.items() if k not in zeros}
            if not live and rhs < 0:
                return True
            if rhs == 0 and all(v > 0 for v in live.values()):
                forced.update(live)
        if not forced:
            return False
        zeros.update(forced)


def verdict(solves):
    assert solves and len({s["sha256"] for s in solves}) == 1
    assert all(s["threads"] == 1 and len(s["sha256"]) == 64 for s in solves)
    result = any((s["solver"] == "copt" and s["status"] == "infeasible") or
                 (s["solver"] == "mosek" and s["status"] == "solsta.prim_infeas_cer"
                  and s["problem_status"] == "prosta.prim_infeas") for s in solves)
    assert not result or not any(s["status"] in ("optimal","solsta.optimal") for s in solves)
    return result


def check(rebuild):
    with gzip.open(HERE / "runs.json.gz", "rt") as stream:
        records = json.load(stream)
    assert len(ORDERS) == len(set(ORDERS)) == 227
    eligible = {i for i,p in enumerate(ORDERS) if max(p) <= 8 and p.count(1) >= 3}
    assert len(eligible) == 89 and set(records["exact"]) == {47,67}
    for i in records["exact"]:
        assert zero_contradiction(ineqs(ORDERS[i], 0, 131, hull_rows(rank)))
    covered = set()
    plain = set()
    retries = set()
    second_opinions = Counter()
    with tempfile.TemporaryDirectory() as scratch:
        path = Path(scratch) / "case.cbf"
        for r in records["conic"]:
            index = r["index"]
            assert index in eligible and r["four"] == [0,131] and index not in records["exact"]
            container = retries if r["avoidance"] else plain
            assert index not in container
            container.add(index)
            if verdict(r["solves"]):
                assert {s["solver"] for s in r["solves"]} == {"copt","mosek"}
                covered.add(index)
                second_opinions[sum(verdict([s]) for s in r["solves"])] += 1
            if rebuild:
                extra = list(hull_rows(rank))
                if r["avoidance"]:
                    extra.extend(avoidance_rows(index))
                result = export(path, index, *r["four"], extra)
                assert result == r["build"]
                assert hashlib.sha256(path.read_bytes()).hexdigest() == r["solves"][0]["sha256"]
        intervals = Counter()
        for r in records["plain_bins_224"]:
            lo, hi = r["four"]
            assert r["index"] == 224 and r["avoidance"] is False
            assert 0 <= lo <= hi <= 131 and verdict(r["solves"])
            intervals.update(range(lo,hi+1))
            if rebuild:
                assert export(path,224,lo,hi,hull_rows(rank)) == r["build"]
                assert hashlib.sha256(path.read_bytes()).hexdigest() == r["solves"][0]["sha256"]
        assert intervals == Counter(range(132)) and len(records["plain_bins_224"]) == 5
    assert second_opinions == {1:17, 2:70}
    assert retries == {224} and plain == covered == eligible-set(records["exact"])
    print("227 orders covered, with 138 analytic exclusions, 2 exact presolve contradictions,")
    print("and 87 orders excluded by explicit numerical infeasibility verdicts.")
    print("A separate five-bin exclusion at order 224 uses the original model.")
    if rebuild:
        total = len(records["conic"]) + len(records["plain_bins_224"])
        print(f"All {total} CBF inputs regenerated with matching SHA-256.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true")
    check(parser.parse_args().rebuild)
