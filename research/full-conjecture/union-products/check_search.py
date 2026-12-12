"""Replay the projection LP on small uniform and increasing laws."""
import argparse
from collections import Counter
from itertools import combinations
from math import gcd
from multiprocessing import Pool
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")

base = Path(__file__).resolve().parent
solve = run_path(str(base / "rate_search.py"))["solve"]
representatives = run_path(str(base / "check_conditional.py"))["representatives"]
families = run_path(str(base / "check_rates.py"))["families"]


def weighted(n, limit):
    for rows in families(n):
        F = sorted(rows)
        for m in range(len(F)+1, limit+1):
            for cut in combinations(range(1, m), len(F)-1):
                counts = [y-x for x, y in zip((0,)+cut, cut+(m,))]
                if gcd(*counts) > 1 or len(set(counts)) == 1:
                    continue
                C = dict(zip(F, counts))
                if all(C[x | y] >= C[x] for x in F for y in F):
                    yield n, list(C.items()), 1


def uniform():
    for rows, weight in representatives(5):
        yield 5, [(x, 1) for x in sorted(rows)], weight


def test(case):
    n, counts, weight = case
    data = dict(n=n, counts=counts)
    result, sign = solve(data)
    assert sign >= 0, result
    if n == 5:
        varying = {tuple(x >> i & 1 for x, _ in counts) for i in range(n)}
        k = sum(len(set(col)) > 1 for col in varying)
        assert (sign == 0) == (len(counts) == 1 << k)
    return sign, len(result["tests"]), weight


def run(jobs):
    # Compare the flow routine with independent exhaustive upper-set searches.
    s = run_path(str(base / "rate_search.py"))
    fit = run_path(str(base / "check_rates.py"))["fit"]
    seen = set()
    for F in families(4):
        for S in range(15):
            P = Counter(x & S for x in F)
            entries = tuple(sorted(P.items()))
            if entries not in seen:
                seen.add(entries)
                assert s["capacity_factor"](P, dict(s["fitted"](entries))) == fit(entries)
    print(f'four-point cross-checks={len(seen)}', flush=True)
    with Pool(jobs) as pool:
        for title, cases in [('increasing n=3 mass<=16', weighted(3, 16)),
                             ('increasing n=4 mass<=7', weighted(4, 7)),
                             ('uniform n=5', uniform())]:
            totals = Counter()
            num = max_support = 0
            for sign, support, weight in pool.imap_unordered(test, cases, chunksize=64):
                totals[sign] += weight
                max_support = max(max_support, support)
                num += 1
            print(f'{title}: solved={num} labelled={sum(totals.values())} '
                  f'above={totals[1]} equal={totals[0]} max_prices={max_support}', flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--jobs", type=int, default=1)
    run(parser.parse_args().jobs)
