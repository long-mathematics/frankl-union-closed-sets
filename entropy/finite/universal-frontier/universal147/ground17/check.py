"""Verify two covers of all normalized 17-point, 145-member, triple-free orders."""

import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from model import N, M, L, ORDERS, screen, fixed, grouped, locked, FRONT


def verdict(s):
    return (s["solver"], s["status"]) == ("copt", "infeasible") or (
        s["solver"],
        s["status"],
        s.get("problem_status"),
    ) == ("mosek", "solsta.prim_infeas_cer", "prosta.prim_infeas")


def check_status(solvers):
    assert solvers and all(
        s["threads"] == 1 and s["status"] not in ("optimal", "solsta.optimal")
        for s in solvers
    )
    hashes = {s["sha256"] for s in solvers}
    assert (
        len(hashes) == 1
        and len(bytes.fromhex(next(iter(hashes)))) == 32
        and any(verdict(s) for s in solvers)
    )
    return hashes.pop()


def check(rebuild=False):
    sys.path.insert(0, str(FRONT/"universal147/ground19"))
    from comparable import gain
    assert gain(N,M)>=462
    home = Path(__file__).resolve().parent
    with gzip.open(home / "runs.json.gz", "rt") as stream:
        data = json.load(stream)
    with gzip.open(FRONT / "universal145/next-orders/runs.json.gz", "rt") as stream:
        prior = json.load(stream)
    eligible, packed = map(set, screen(N, M, 0))
    assert len(ORDERS) == 293 and len(eligible) == 252 and len(packed) == 130
    previous = set()
    antichain = ORDERS.index((1,) * N)
    anti_record = None
    for row in prior:
        if row["points"] == 17:
            assert row["members"] == 145
            check_status(row["solvers"])
            assert not previous.intersection(row["indices"])
            previous.update(row["indices"])
            if row["indices"] == [antichain]:
                anti_record = row
    assert anti_record is not None and len(previous) == 22
    target = eligible - packed - previous
    assert len(target) == 100
    checked = set()
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "case.cbf"
        row = data["compact"]
        assert (
            set(row["indices"]) == eligible - {antichain} and len(row["indices"]) == 251
        )
        assert row["model"] == "locked" and (row["low"], row["high"]) == (0, L)
        digest = check_status(row["solves"])
        assert {s["solver"] for s in row["solves"] if verdict(s)} == {"mosek", "copt"}
        if rebuild:
            assert (
                locked(path, row["indices"]) == row["build"]
                and sha256(path.read_bytes()).hexdigest() == digest
            )
        for row in data["backup"]:
            ids, lo, hi = row["indices"], row["low"], row["high"]
            assert (
                ids
                and set(ids) <= target
                and ids == sorted(set(ids))
                and 0 <= lo <= hi <= L
            )
            digest = check_status(row["solves"])
            assert row["sha256"] == digest
            checked.update((i, q) for i in ids for q in range(lo, hi + 1))
            if rebuild:
                extra = row.get("extra")
                if row["model"] == "group":
                    assert extra == "e0"
                    info = grouped(path, ids, lo, hi, products=True, refined=True)
                else:
                    assert (
                        row["model"] == "fixed"
                        and len(ids) == 1
                        and extra in (None, "i3", "e3")
                    )
                    info = fixed(
                        path,
                        ids[0],
                        lo,
                        hi,
                        products=extra is not None,
                        highest=3 if extra else 0,
                        refined=extra == "e3",
                    )
                assert (
                    info == row["build"]
                    and sha256(path.read_bytes()).hexdigest() == digest
                ), (ids, lo, hi, extra)
    assert checked == {(i, q) for i in target for q in range(L + 1)}
    print(
        "251 non-antichain orders covered simultaneously, plus the earlier antichain exclusion."
    )
    print(
        f"Independent route covers {len(checked):,} remaining order/count cells with {len(data['backup'])} inputs."
    )
    if rebuild:
        print("All 106 new input hashes match.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true")
    check(parser.parse_args().rebuild)
