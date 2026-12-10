"""Verify all multiple-triple branches of the 143–149 universal size frontier."""
import argparse
from collections import Counter
import gzip
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

from triple_bases import audit_words, build

HERE = Path(__file__).resolve().parent
FRONT = HERE.parents[1]
spec = spec_from_file_location("direct_transfer", FRONT / "sixteen151/structure/transfer.py")
transfer = module_from_spec(spec)
spec.loader.exec_module(transfer)


def read(path):
    with gzip.open(path, "rt") as stream:
        return json.load(stream)


def sources():
    previous = {(18,6): transfer.price_archive("rank")["18-143-6"],
                (20,3): read(HERE.parent / "multiple/certificates.json.gz")["20-141-3"]}
    high = read(FRONT / "higher-ranks/certificates.json.gz")
    for n, j, m in [(19,5,143), (19,6,149), (20,5,149), (20,6,149),
                    (21,4,149), (21,5,149), (21,6,149), (21,7,149)]:
        previous[n,j] = high[f"{n}-{m}-{j}"]
    fresh = read(HERE / "certificates.json.gz")
    expected = {(n,j) for n in range(17,22) for j in range(2,n//3+1)}
    if set(fresh) != {f"{n}-149-{j}" for n,j in expected-previous.keys()}:
        raise ValueError("Incomplete or extra certificate data")
    for n,j in sorted(expected):
        if (n,j) in previous:
            yield n,j,previous[n,j]
        else:
            yield n,j,fresh[f"{n}-149-{j}"]


def verify(n, j, members, prices, strengthened):
    old = []
    corrections = Counter()
    right = 0
    for tag, price in prices:
        if type(price) is not int or price <= 0:
            raise ValueError("Expected a positive integer multiplier")
        if tuple(tag) not in strengthened:
            old.append((tag, price))
            continue
        terms, rhs = strengthened[tuple(tag)]
        right += price*rhs
        for key, coefficient in terms:
            corrections[key] += price*coefficient
    coefficients, rhs, entropy_price = transfer.collect(n, j, members, old)
    coefficients.update(corrections)
    right += rhs + entropy_price*transfer.fixed.entropy_rhs(n, members-n-2)
    if transfer.margin(n,j,members,coefficients,right) <= 0:
        raise ValueError(f"Nonpositive separation at {(n,members,j)}")


def main(only):
    audit_words()
    transfer.multiple.audit_trace_rows()
    checked = Counter()
    for n, j, prices in sources():
        targets = (149,) if n == 21 else (143,145,147,149)
        if only is not None and only not in targets:
            continue
        rows = build(transfer.fixed,n,j)
        for m in targets if only is None else (only,):
            verify(n,j,m,prices,rows)
            checked[m] += 1
    required = {143:19, 145:19, 147:19, 149:25}
    for m in required if only is None else (only,):
        if checked[m] != required[m]:
            raise ValueError(f"Incomplete case inventory at {m} members")
        print(f"{m} members: all {checked[m]} multiple-triple cases verified in integers")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--members", type=int, choices=(143,145,147,149))
    main(parser.parse_args().members)
