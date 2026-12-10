"""Check complete order coverage, exact zero substitutions, and numerical verdicts."""
import argparse
from collections import Counter
from functools import cache
import gzip
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import tempfile

from groups import HERE, FRONT, ORDERS, export as group_export
from model import export as fixed_export, ineqs, rank
from output_profiles import hull_rows

spec = spec_from_file_location("previous_one_triple_checks", FRONT / "sixteen149/one-triple/check.py")
previous = module_from_spec(spec)
spec.loader.exec_module(previous)


spec = spec_from_file_location("grouped_histogram_checks", FRONT / "grouped-cones/check.py")
histograms = module_from_spec(spec)
spec.loader.exec_module(histograms)


@cache
def check_marked_layers(indices):
    candidates = [histograms.mark_layers(ORDERS[i]) for i in indices]
    fixed = [a for a in range(3,17) if len({len(rows.get(a, ())) for rows in candidates}) == 1]
    expected = histograms.mark_histogram(candidates[0], fixed)
    triple = 7 << 13
    for layers in candidates:
        assert histograms.mark_histogram(layers, fixed) == expected
        for b, marks in layers.items():
            unions = Counter((triple | mark).bit_count() for mark in marks)
            if b == 15:
                assert unions == +Counter({15:len(marks)-3, 16:3})
            else:
                assert unions == Counter({b:len(marks)})


def check(rebuild):
    with gzip.open(HERE / "runs.json.gz", "rt") as stream:
        records = json.load(stream)
    assert len(ORDERS) == len(set(ORDERS)) == 227
    eligible = {i for i,p in enumerate(ORDERS) if max(p)<=8 and p.count(1)>=3}
    assert len(eligible)==89
    seen=set()
    for m in (143,145,147):
        covered=Counter()
        counts=Counter()
        with tempfile.TemporaryDirectory() as scratch:
            cbf=Path(scratch)/"case.cbf"
            for r in records["exact"]:
                if r["members"]!=m:
                    continue
                i=r["index"]
                assert i in eligible
                assert previous.zero_contradiction(ineqs(ORDERS[i],0,m-18,hull_rows(rank),members=m))
                covered[i]+=1
                counts["exact"]+=1
            for r in records["conic"]:
                if r["members"]!=m:
                    continue
                indices=r["indices"]
                assert len(indices)==len(set(indices)) and set(indices)<=eligible
                label=(m,r["type"],tuple(indices))
                assert label not in seen
                seen.add(label)
                if previous.verdict(r["solves"]):
                    covered.update(indices)
                    counts[r["type"]]+=1
                if r["type"]=="fixed":
                    assert len(indices)==1
                    if rebuild:
                        b=fixed_export(cbf,indices[0],extra=hull_rows(rank),members=m)
                else:
                    assert r["type"]=="group"
                    check_marked_layers(tuple(indices))
                    if rebuild:
                        b=group_export(cbf,m,indices)
                if rebuild:
                    assert b==r["build"]
                    assert hashlib.sha256(cbf.read_bytes()).hexdigest()==r["solves"][0]["sha256"]
        assert covered == Counter(eligible)
        print(f"{m} members: 138 analytic exclusions and 89 orders covered by "
              f"{counts['group']} groups, {counts['fixed']} fixed-order conic checks, "
              f"and {counts['exact']} exact presolve contradictions.")
    if rebuild:
        print(f"Regenerated all {len(records['conic'])} CBF inputs with matching SHA-256.")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild",action="store_true")
    check(parser.parse_args().rebuild)
