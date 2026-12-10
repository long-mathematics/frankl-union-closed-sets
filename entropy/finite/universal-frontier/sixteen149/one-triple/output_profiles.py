"""Classify the proper subsets of each selected five- or six-point output."""
from functools import cache
import gzip
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent


def all_subsets(choices):
    for k in range(len(choices)+1):
        yield from combinations(choices, k)


def enumerate_profiles(u):
    top = (1 << u) - 1
    fours = [s for s in range(top) if s.bit_count() == 4]
    fives = [s for s in range(top) if s.bit_count() == 5]
    profiles = set()
    for triple in (0, 7):
        for count in range((4 if u == 5 else 6)+1):
            for selected in combinations(fours, count):
                if any(sum(a & host == a for a in selected) > 4 for host in fives):
                    continue
                unions = [a | b for a,b in combinations(selected, 2)]
                y44 = 2 * unions.count(top)
                with_triple = [a | triple for a in selected] if triple else []
                y34 = with_triple.count(top)
                required = set(unions + with_triple).intersection(fives)
                for free in all_subsets([s for s in fives if s not in required]):
                    known = [*required, *free]
                    k = len(known)
                    y35 = sum(triple | s == top for s in known) if triple else 0
                    y45 = sum(a | s == top for a in selected for s in known)
                    profiles.add((int(bool(triple)), count, k, y34, y35, y44, y45, k*(k-1)))
    return sorted(profiles)


@cache
def saved():
    with gzip.open(HERE / "output-profiles.txt.gz", "rt") as stream:
        rows = [tuple(map(int, line.split())) for line in stream]
    return {u: [r[1:] for r in rows if r[0]==u] for u in (5,6)}


def hull_rows(rank):
    for u, profiles in saved().items():
        coordinates = [rank.k(3,u,u), rank.k(4,u,u), rank.k(5,u,u),
                       rank.k(3,4,u), rank.k(3,5,u), rank.k(4,4,u),
                       rank.k(4,5,u), rank.k(5,5,u)]
        active = list(range(8)) if u == 6 else [0,1,3,5]
        for c in [-1, *active]:
            terms = [(rank.F(u) if c == -1 else coordinates[c], 1)]
            terms.extend((("u-local",u,i), -1 if c == -1 else -p[c]) for i,p in enumerate(profiles))
            yield terms, 0
            yield [(v,-a) for v,a in terms], 0


if __name__ == "__main__":
    for u, profiles in saved().items():
        assert enumerate_profiles(u) == profiles
        print(f"{u}-point outputs: verified {len(profiles)} local profiles")
