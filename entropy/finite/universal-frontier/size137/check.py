"""Verify nine 137-member disjoint-triple cases with exact integer arithmetic."""
from collections import Counter
import gzip
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
FINITE = HERE.parents[1]


def load_module(name, path):
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


fixed = load_module("fixed_size_rank", FINITE / "rank-extension/check.py")
orbits = load_module("disjoint_triple_orbits", FINITE / "fifteen/integer-ranks/orbits.py")


def check(n, m, triples, terms):
    residual = m-n-2
    rows = fixed.model(n, m, triples, ())
    orbits.add_orbit_rows(rows, fixed.rank, triples, points=n)
    combined = Counter()
    rhs = 0
    for tag, price in terms:
        if type(price) is not int or price <= 0:
            raise ValueError("Expected a positive integer multiplier.")
        coefficients, right = fixed.inequality(n, rows, tag, residual)
        rhs += right*price
        for var, coefficient in coefficients:
            combined[var] += coefficient*price
    mass = {"y": residual**2, "w": (n+1)*residual, "S": n+1,
            "cube": residual, "profile": residual, "mark-profile": n+1}
    minima = dict.fromkeys(mass, 0)
    for variable, coefficient in combined.items():
        block = "y" if isinstance(variable[0], int) else variable[0]
        minima[block] = min(minima[block], coefficient)
    if sum(mass[b]*minima[b] for b in mass) <= rhs:
        raise ValueError(f"No positive separation for {(n,m,triples)}.")


if __name__ == "__main__":
    with gzip.open(HERE / "proofs.json.gz", "rt") as source:
        proofs = json.load(source)
    required = {f"{n}-137-{j}" for n in (17,18) for j in range(2, n//3+1)}
    if set(proofs) != required:
        raise ValueError("Unexpected list of cases.")
    for key, terms in sorted(proofs.items()):
        n, m, triples = map(int, key.split("-"))
        check(n, m, triples, terms)
        print(f"{n} points, {m} members, {triples} triples: {len(terms)} positive multipliers")
