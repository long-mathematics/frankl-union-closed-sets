"""Count normalized orders and placements meeting the pure-star omission bounds."""

from collections import Counter
from itertools import product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from packing import partitions, screen as earlier_packing


def whole_star_placements(exterior):
    """Give one representative per orbit of B under permutations of equal stars."""
    types = tuple(Counter(exterior).items())
    for selected in product(*(range(copies + 1) for _, copies in types)):
        inside = tuple(
            size for (size, _), count in zip(types, selected) for _ in range(count)
        )
        if sum(inside) >= 8:
            yield inside


def inventory(n, m=143):
    if n not in (17, 18, 19, 20) or m != 143:
        raise ValueError("Tested on 17 through 20 points at 143 members")
    eligible, old_exclusions = earlier_packing(n, m, 1)
    old_exclusions = set(old_exclusions)
    orders = list(partitions(n, n - 3))
    counts = Counter()
    for i in eligible:
        # The unique triple is on three isolated components at these sizes.
        shape = orders[i]
        assert shape[-3:] == (1, 1, 1) and max(shape) <= n - 8
        options = list(whole_star_placements(shape[:-3]))
        remaining = [b for b in options if len(b) >= 5 and max(b) <= sum(b) - 7]
        for stage, placements in (("eligible", options), ("pure-star", remaining)):
            counts[stage, "orders"] += bool(placements) if stage == "pure-star" else 1
            counts[stage, "ranks"] += len({sum(b) for b in placements})
            counts[stage, "placements"] += len(placements)
        if i not in old_exclusions:
            for stage, placements in (("packing", options), ("both", remaining)):
                counts[stage, "orders"] += bool(placements) if stage == "both" else 1
                counts[stage, "ranks"] += len({sum(b) for b in placements})
                counts[stage, "placements"] += len(placements)
    return counts


EXPECTED = {
    17: (123, 1182, 99, 1083, 81, 380),
    18: (164, 1940, 136, 1816, 115, 678),
    19: (219, 3115, 165, 2823, 160, 1165),
    20: (285, 4857, 223, 4494, 218, 1940),
}


if __name__ == "__main__":
    for n, expected in EXPECTED.items():
        result = inventory(n)
        totals = tuple(
            result[stage, what]
            for stage in ("eligible", "packing", "both")
            for what in ("orders", "placements")
        )
        assert totals == expected
        print(
            f"{n} points: eligible {totals[:2]}, after earlier packing {totals[2:4]}, "
            f"after both screens {totals[4:]} (orders, placements)."
        )
