"""Check the 139-member tree and orbit records against every admissible partition."""
from collections import Counter
import gzip
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check_sweep(n, j, record, tree, hierarchy):
    assert (tree["n"], tree["members"], tree["triples"]) == (n, 139, j)
    orders = list(hierarchy.partitions(n, n - 3))
    hierarchy.check(tree)
    reached = set(tree["survivors"])
    survivors = []
    for row in record["orbits"]:
        i = row["index"]
        reached.remove(i)
        assert (row["n"], row["members"], row["triples"]) == (n, 139, j)
        assert tuple(row["parts"]) == orders[i]
        stages = [row[k] for k in ("fixed_marks", "marked_profiles", "closure_and_degrees")
                  if k in row]
        assert stages and all(s == 2 for s in stages[:-1])
        assert stages[-1] in (2, 3)
        if stages[-1] == 2:
            assert len(stages) == 3
            survivors.append(i)
    assert not reached
    return survivors


def load_checker(name, file):
    spec = spec_from_file_location(name, file)
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def verify_prices(n, j, prices, fixed, orbits, m=139):
    residual = m - n - 2
    rows = fixed.model(n, m, j, ())
    orbits.add_orbit_rows(rows, fixed.rank, j, points=n)
    # Centers of the nontrivial stars give one marked row each, missing the
    # entire star. The stars are disjoint subsets of the n ground points.
    rows.add([(fixed.rank.S(b), n-b) for b in range(3, n-1)], "stars", bb=n)
    coefficients = Counter()
    rhs = 0
    for tag, weight in prices:
        assert type(weight) is int and weight > 0
        terms, bound = fixed.inequality(n, rows, tag, residual)
        rhs += weight * bound
        for variable, value in terms:
            coefficients[variable] += weight * value
    mass = {"y": residual**2, "w": (n+1)*residual, "S": n+1, "cube": residual,
            "profile": residual, "mark-profile": n+1}
    minimum = dict.fromkeys(mass, 0)
    for variable, coefficient in coefficients.items():
        block = "y" if type(variable[0]) is int else variable[0]
        minimum[block] = min(minimum[block], coefficient)
    assert sum(mass[k]*minimum[k] for k in mass) > rhs


def main():
    with gzip.open(HERE / "runs.json.gz", "rt") as stream:
        data = json.load(stream)
    with gzip.open(HERE.parent / "rank-certificates.json.gz", "rt") as stream:
        base = json.load(stream)
    with gzip.open(HERE.parent / "marked/tree-runs.json.gz", "rt") as stream:
        trees = {(r["n"], r["triples"]): r for r in json.load(stream)
                 if r["members"] == 139 and r["n"] in (17, 18) and r["star_degrees"]}
    hierarchy = load_checker("marked_tree", HERE.parent / "marked/tree_replay.py")
    verifier = load_checker("fixed_rank", HERE.parents[1] / "rank-extension/check.py")
    orbits = load_checker("completion_orbits", HERE.parents[1] / "fifteen/integer-ranks/orbits.py")
    assert set(data) == {f"{n}-139-{j}" for n in (17, 18) for j in range(n//3+1)}
    for key, record in sorted(data.items()):
        n, m, j = map(int, key.split("-"))
        if "baseline" in record:
            assert record == {"baseline": True}
            verifier.verify(n, m, j, (), base[key])
            print(f"{key}: exact rank certificate")
        elif "prices" in record:
            verify_prices(n, j, record["prices"], verifier, orbits)
            print(f"{key}: exact disjoint-triple certificate")
        else:
            survivors = check_sweep(n, j, record, trees[n, j], hierarchy)
            assert survivors == record["survivors"]
            print(f"{key}: {len(survivors)} feasible orbit LPs, indices {survivors}")


if __name__ == "__main__":
    main()
