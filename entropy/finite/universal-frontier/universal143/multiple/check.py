"""Verify 18-, 19-, and 20-point multiple-triple minimum-counterexample cases at 141 members."""
import gzip
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
FRONTIER = HERE.parents[1]
spec = spec_from_file_location("size_transfer", FRONTIER / "sixteen151/structure/transfer.py")
transfer = module_from_spec(spec)
spec.loader.exec_module(transfer)


def read(path):
    with gzip.open(path, "rt") as source:
        return json.load(source)


def check_transfer(n, j, prices):
    c, rhs, entropy_price = transfer.collect(n, j, 141, prices)
    rhs += entropy_price * transfer.fixed.entropy_rhs(n, 141-n-2)
    if transfer.margin(n, j, 141, c, rhs) <= 0:
        raise ValueError(f"Nonpositive transfer separation on {n} points with {j} triples")


def main():
    new = read(HERE / "certificates.json.gz")
    if set(new) != {"18-141-2", "19-141-2", "20-141-2", "20-141-3"}:
        raise ValueError("Unexpected inventory of new certificates")
    rank = transfer.price_archive("rank")
    higher = read(FRONTIER / "higher-ranks/certificates.json.gz")
    transferred = {
        (18, 3): transfer.price_archive("size139")["18-139-3"]["prices"],
        (18, 4): transfer.price_archive("size137")["18-137-4"],
        (19, 3): read(FRONTIER / "higher-ranks/disjoint139/certificates.json.gz")["3"],
    }
    transfer.multiple.audit_trace_rows()
    for n in (18, 19, 20):
        for j in range(2, n//3+1):
            name = f"{n}-141-{j}"
            if name in new:
                prices = new[name]
                transfer.multiple.verify(n, 141, j, prices)
                method = "new profile certificate"
            elif (n, j) in transferred:
                prices = transferred[n, j]
                check_transfer(n, j, prices)
                method = "transferred certificate"
            else:
                prices = (rank if n == 18 else higher)[name]
                transfer.fixed.verify(n, 141, j, (), prices)
                method = "initial rank certificate"
            print(f"{name}: {method}, {len(prices)} positive integer multipliers")


if __name__ == "__main__":
    main()
