"""Check coverage of recorded star-profile trees without calling an optimizer."""
from collections import Counter
import gzip
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def partitions(total, upper):
    if not total:
        yield ()
    for size in range(min(upper, total), 0, -1):
        for tail in partitions(total - size, size):
            yield (size,) + tail


def check(record):
    n = record["n"]
    counts = []
    for parts in partitions(n, n - 3):
        ranks = Counter(n - size for size in parts)
        ranks[n - 1] += sum(size - 1 for size in parts)
        ranks[n] += 1
        counts.append(ranks)
    if record["orders"] != len(counts):
        raise ValueError("incorrect number of partitions")
    rows = record["nodes"]
    nodes = {r["path"]: r for r in rows}
    outcomes = {int(z): nr for z, nr in record["status_counts"].items()}
    if (len(nodes) != len(rows) or len(rows) != record["lp_calls"]
            or Counter(r["status"] for r in rows) != outcomes):
        raise ValueError("duplicate node or inconsistent solver counts")
    survivors = []

    def visit(path, indices):
        node = nodes.pop(path)
        if node["count"] != len(indices) or not indices:
            raise ValueError("wrong descendant count")
        if node["status"] == 3:
            if "split" in node or "survivors" in node:
                raise ValueError("infeasible node has descendants")
        elif "split" in node:
            b, threshold = node["split"]
            if node["status"] != 2 or not 3 <= b < n:
                raise ValueError("invalid partition split")
            visit(path + "0", [i for i in indices if counts[i][b] <= threshold])
            visit(path + "1", [i for i in indices if counts[i][b] > threshold])
        else:
            if sorted(node["survivors"]) != indices:
                raise ValueError("missing unresolved descendants")
            survivors.extend(indices)

    if record["flat"]:
        for i in range(len(counts)):
            visit(str(i), [i])
    else:
        visit("", list(range(len(counts))))
    if nodes or sorted(survivors) != record["survivors"]:
        raise ValueError("unused nodes or wrong leaf inventory")


if __name__ == "__main__":
    with gzip.open(HERE / "tree-runs.json.gz", "rt") as stream:
        records = json.load(stream)
    for rec in records:
        check(rec)
    print(f"Verified node membership and coverage for {len(records)} recorded LP screens.")
