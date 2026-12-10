"""Verify exact separating inequalities for named fifteen-point triple layers.

Only the Python standard library is required. The local catalogue enumerates
all union-closed families on a component before checking stability under
unions with its designated triples.
"""

from collections import Counter, defaultdict
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations
from pathlib import Path
import gzip
import json

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("trace_catalogue", HERE.parent / "moments/check.py")
trace = module_from_spec(spec)
spec.loader.exec_module(trace)

N = 15
TOP = (1 << N) - 1
COMPONENTS = {"P1": (7,), "P2": (7, 28), "D2": (7, 11)}


def require(condition, message):
    if not condition:
        raise ValueError(message)


@cache
def component(name):
    generators = COMPONENTS[name]
    size = max(generators).bit_length()
    representatives = list(range(1 << size))
    for perm in permutations(range(size)):
        rename = [sum(1 << perm[j] for j in range(size) if mask >> j & 1)
                  for mask in range(1 << size)]
        if {rename[g] for g in generators} == set(generators):
            representatives = list(map(min, representatives, rename))
    local_orbits = sorted(set(representatives))
    members = tuple(tuple(j for j, rep in enumerate(representatives) if rep == r)
                    for r in local_orbits)
    return size, representatives, members


@cache
def catalogue(name):
    size, _, orbits = component(name)
    width = 1 << size
    # For every possible union target, gather all source traces that would
    # force it by taking a union with one of the named triples.
    predecessors = defaultdict(int)
    for source in range(width):
        for triple in COMPONENTS[name]:
            target = source | triple
            if target != source and target != width - 1:
                predecessors[1 << target] |= 1 << source
    needs = tuple(predecessors.items())
    masks = [sum(1 << t for t in orbit) for orbit in orbits]
    profiles = set()
    occupied = 0
    for family in trace.closed_families(size):
        if not (family >> (width - 1)):
            continue
        if any(not (family & target) and family & sources for target, sources in needs):
            continue
        profiles.add(tuple((family & mask).bit_count() for mask in masks))
        occupied += 1
    print(f"{name}: {occupied} occupied labelled trace families, {len(profiles)} profiles.")
    return tuple(profiles)


@cache
def restricted(name, fixed):
    return [p for p in catalogue(name) if all(p[j] == value for j, value in fixed)]


def orbits(parts):
    offsets = []
    triples = set()
    used = 0
    for name in parts:
        size, representatives, _ = component(name)
        offsets.append((name, used, (1 << size) - 1, representatives))
        triples.update(t << used for t in COMPONENTS[name])
        used += size
    require(used <= N, "component support exceeds fifteen")
    names = {}
    index = []
    for s in range(TOP + 1):
        blocks = tuple(sorted((name, rep[(s >> offset) & mask]) for name, offset, mask, rep in offsets))
        key = blocks, (s >> used).bit_count()
        index.append(names.setdefault(key, len(names)))
    counts = Counter(index)
    closure = {0, TOP}
    for t in triples:
        closure |= {u | t for u in closure}
    required = {index[s] for s in closure}
    forbidden = {index[s] for s in range(1, TOP + 1)
                 if s.bit_count() < 3 or (s.bit_count() == 3 and s not in triples)}
    require(required.isdisjoint(forbidden), "inconsistent fixed sets")
    return index, counts, required, forbidden, triples, offsets


def subsets(s):
    u = s
    while True:
        yield u
        if u == 0:
            break
        u = (u - 1) & s


def verify(record):
    parts = record["parts"]
    require(parts == sorted(parts) and all(p in COMPONENTS for p in parts), "unknown layer")
    ids, counts, required, forbidden, triples, offsets = orbits(parts)
    lhs = Counter()
    rhs = 0
    for tag, weight in record["global"]:
        require(type(weight) is int and weight > 0, "invalid multiplier")
        kind, *args = tag
        if kind == "rare":
            bit, = args
            require(type(bit) is int and 0 <= bit < N, "point outside the ground")
            for s, j in enumerate(ids):
                lhs[j] += weight if (s >> bit) & 1 else -weight
            rhs -= weight
        elif kind == "cap":
            u, k = args
            size = u.bit_count()
            require(type(u) is int and 0 < u <= TOP and type(k) is int, "invalid rank cap")
            if (size, k) == (9, 4):
                # At most 11 four-sets in eight points (Pulaj and Wood).
                # Each four-set occurs in five of the nine one-point deletions.
                before, after = 11, 9 * 11 // 5
            else:
                require(k == size - 1 and k >= 4, "unsupported local rank cap")
                # Two distinct facets force their union. For size five, Morris
                # rules out all five four-element facets in a counterexample.
                before, after = 1, (4 if size == 5 else size)
            for s in subsets(u):
                if s.bit_count() == k:
                    lhs[ids[s]] += weight
            lhs[ids[u]] -= weight * (after - before)
            rhs += weight * before
        else:
            raise ValueError(f"unsupported global inequality {tag!r}")

    offsets_by_name = {}
    for name, offset, mask, _ in offsets:
        offsets_by_name.setdefault(name, (offset, mask))
    for name, exterior, weights, saved_upper in record["local"]:
        offset, mask = offsets_by_name[name]
        require(type(exterior) is int and 0 <= exterior <= TOP and not (exterior & (mask << offset)),
                "the exterior overlaps the anchor")
        _, _, local_orbits = component(name)
        require(len(weights) == len(local_orbits) and all(type(w) is int for w in weights),
                "incorrect local weight vector")
        fixed = []
        for j, (orbit, w) in enumerate(zip(local_orbits, weights)):
            classes = {ids[exterior | (t << offset)] for t in orbit}
            require(len(classes) == 1, "component automorphism changed the global orbit")
            group, = classes
            if group in forbidden:
                fixed.append((j, 0))
            if group in required:
                fixed.append((j, len(orbit)))
            lhs[group] += w * len(orbit)
        # Include the empty fibre even when the known sets force occupancy.
        maximum = max((sum(x * w for x, w in zip(profile, weights))
                       for profile in restricted(name, tuple(fixed))), default=0)
        maximum = max(0, maximum)
        require(maximum == saved_upper, "incorrect local support bound")
        rhs += maximum

    lower = sum(c if g in required else 0 if g in forbidden else min(0, c)
                for g, c in lhs.items())
    require(lower - rhs == record["gap"] and lower > rhs, "combined inequalities fail")
    print(f"{' '.join(parts)}: {len(record['global'])} global and {len(record['local'])} local "
          f"inequalities, exact contradiction margin {lower - rhs}.")


def main():
    with gzip.open(HERE / "hull-certificates.json.gz", "rt", encoding="utf-8") as f:
        records = json.load(f)
    expected = {19: ["D2", "D2", "P1"], 23: ["D2", "P1", "P2"],
                27: ["P1", "P2", "P2"], 43: ["P2", "P2", "P2"]}
    require(len(records) == len(expected) and
            {r["index"]: r["parts"] for r in records} == expected, "incomplete layer inventory")
    for record in records:
        verify(record)


if __name__ == "__main__":
    main()
