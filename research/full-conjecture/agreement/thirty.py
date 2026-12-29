"""Check the equality case certificates for thirty unpaired incidences."""
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
import gzip
import json
import runpy

base = runpy.run_path(str(Path(__file__).with_name("boundary.py")))
require = base["require"]
exception = (1, 1, 1, 2, 4, 16, 170, 204, 240)


def replay(labels, parity, R, node, yes=(), no=()):
    if all(type(x) is int for x in node):
        base["verify"](labels, parity, R, tuple(node), yes, no)
        return 1
    test, left, right = node
    i, j, k = test
    require(0 <= i < j < len(labels) and 0 <= k < len(labels))
    relation = (i, j, k)
    return (replay(labels, parity, R, left, yes+(relation,), no)
            + replay(labels, parity, R, right, yes, no+(relation,)))


certs = {}
with gzip.open(Path(__file__).with_name("thirty.jsonl.gz"), "rt") as f:
    for line in f:
        old, parity, R, tree = json.loads(line)
        key = tuple(sorted(old)), parity
        require(key not in certs)
        certs[key] = tuple(old), R, tree

survivors = []
total = Counter()
for d in combinations_with_replacement(range(6, 19, 2), 3):
    if sum(d) != 30:
        continue
    masks = [m for m in base["costs"] if all(x != 6 or m.bit_count() == 1 or
             any(t & j for t in base["rows"](m)) for j, x in zip(base["bits"], d))]
    counts = Counter()
    for ls in base["enumerate_profiles"](tuple(x//2 for x in d for _ in range(2)), masks):
        if not base["supported"](ls):
            continue
        if ls == exception:
            survivors.append((d, ls))
            continue
        for parity in (0, 1):
            labels, R, tree = certs.pop((ls, parity))
            leaves = replay(labels, parity, R, tree)
            counts["cases"] += 1
            counts["split"] += int(leaves > 1)
            counts["leaves"] += leaves
    print(d, dict(counts))
    total.update(counts)

require(not certs and survivors == [((10, 10, 10), exception)])
print("Totals", dict(total))
print("Unresolved", survivors)
