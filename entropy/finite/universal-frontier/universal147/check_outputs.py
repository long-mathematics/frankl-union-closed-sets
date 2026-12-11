"""Enumerate labelled five- and six-point outputs, including all ordered preimages."""

from itertools import combinations
from output_entropy import weights
from output_profiles import saved


def subcollections(items, maximum):
    for k in range(min(len(items), maximum) + 1):
        yield from combinations(items, k)


def check():
    class Rank:
        @staticmethod
        def F(a):
            return ("F", a)

    cells = weights(Rank)
    if cells[4] != [(("F", 4), 1)]:
        raise ValueError("Invalid diagonal multiplicity for a four-set")
    for u, table in saved().items():
        top = (1 << u) - 1
        fours = [a for a in range(top) if a.bit_count() == 4]
        fives = [a for a in range(top) if a.bit_count() == 5]
        expected = {table[i]: w for (_, _, i), w in cells[u]}
        seen = set()
        count = 0
        for four in subcollections(fours, 4 if u == 5 else 6):
            if any(sum(a & host == a for a in four) > 4 for host in fives):
                continue
            proper_unions = {a | b for a, b in combinations(four, 2) if a | b != top}
            for extra in subcollections(
                [a for a in fives if a not in proper_unions], len(fives)
            ):
                five = (*proper_unions, *extra)
                family = (top, *four, *five)
                w = sum(a | b == top for a in family for b in family)
                profile = (
                    0,
                    len(four),
                    len(five),
                    0,
                    0,
                    sum(a | b == top for a in four for b in four),
                    sum(a | b == top for a in four for b in five),
                    sum(a | b == top for a in five for b in five),
                )
                if expected.get(profile) != w:
                    raise ValueError(
                        f"Incorrect multiplicity on {u} points for {profile}"
                    )
                seen.add(profile)
                count += 1
        if seen != set(expected):
            raise ValueError("Missing admissible profile")
        print(
            f"{u}-point outputs: {len(seen)} triple-free profiles, {count} labelled configurations checked."
        )


if __name__ == "__main__":
    check()
