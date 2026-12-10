"""Replay the 19-point group coverage and verify every common marked-pair histogram."""
import argparse
from collections import Counter, defaultdict
from functools import cache
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "marked"))
from tree_replay import check as check_tree, partitions


@cache
def mark_layers(shape):
    top = (1 << sum(shape))-1
    layers = defaultdict(list)
    layers[sum(shape)].append(top)
    offset = 0
    for size in shape:
        block = sum(1 << p for p in range(offset, offset+size))
        layers[sum(shape)-size].append(top ^ block)
        layers[sum(shape)-1].extend(top ^ (1 << p) for p in range(offset+1, offset+size))
        offset += size
    return layers


def mark_histogram(layers, fixed):
    return Counter((a, b, (s | t).bit_count()) for a in fixed for b in fixed
                   for s in layers.get(a, ()) for t in layers.get(b, ()))


def check_groups(trees, records):
    orders = list(partitions(19, 16))
    if len(orders) != 486 or sorted(t["triples"] for t in trees) != [0,1]:
        raise ValueError("incorrect tree inventory")
    expected = {}
    for tree in trees:
        if (tree["n"], tree["members"], tree["three_centers"], tree["star_degrees"]) != (19,139,True,True):
            raise ValueError("wrong tree scope")
        check_tree(tree)
        expected[tree["triples"]] = set(tree["survivors"])
    check_records(expected, orders, records)


def check_records(expected, orders, records):
    n = sum(orders[0])
    covered = defaultdict(set)
    successful = Counter()
    for row in records:
        j = row["triples"]
        ids = row["indices"]
        if not ids or not set(ids) <= expected[j] or len(set(ids)) != len(ids):
            raise ValueError("unexpected group membership")
        layers = [mark_layers(orders[i]) for i in ids]
        fixed = [b for b in range(3,n+1) if len({len(layer.get(b, ())) for layer in layers}) == 1]
        first = mark_histogram(layers[0], fixed)
        if any(mark_histogram(layer, fixed) != first for layer in layers[1:]):
            raise ValueError("the chosen marked Gram matrix is not common to this group")
        ms, cp = row["mosek"], row["copt"]
        if (ms["solver"], cp["solver"]) != ("mosek", "copt") or ms["sha256"] != cp["sha256"]:
            raise ValueError("solver inputs do not match")
        if ms["threads"] != 1 or cp["threads"] != 1:
            raise ValueError("unexpected solver thread count")
        excluded = (ms["status"], ms["problem_status"]) == ("solsta.prim_infeas_cer", "prosta.prim_infeas") or cp["status"] == "infeasible"
        if excluded:
            if ms["status"] == "solsta.optimal" or cp["status"] == "optimal":
                raise ValueError("conflicting solver conclusions")
            if set(ids) & covered[j]:
                raise ValueError("overlap in final group inventory")
            covered[j].update(ids)
            successful[j] += 1
    if covered != expected:
        raise ValueError("incomplete final coverage")
    for j in sorted(expected):
        print(f"{j} triples: {len(orders)} orders, {len(covered[j])} orders tested by cones, {successful[j]} successful conic groups.")


def rebuild_inputs(n, m, records):
    sys.path.insert(0, str(HERE))
    from export import export

    with TemporaryDirectory() as directory:
        output = Path(directory) / "model.cbf"
        for row in records:
            export(output, n, m, row["triples"], row["indices"], row.get("envelopes", True))
            digest = sha256(output.read_bytes()).hexdigest()
            if digest != row["mosek"]["sha256"] or digest != row["copt"]["sha256"]:
                raise ValueError(f"CBF digest mismatch at order indices {row['indices']}")
    print(f"Regenerated {len(records)} CBF inputs with matching SHA-256 digests.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="regenerate each CBF using MOSEK Fusion")
    args = parser.parse_args()
    with gzip.open(HERE / "trees.json.gz", "rt") as f, gzip.open(HERE / "runs.json.gz", "rt") as g:
        trees, records = json.load(f), json.load(g)
    check_groups(trees, records)
    if args.rebuild:
        rebuild_inputs(19, 139, records)
