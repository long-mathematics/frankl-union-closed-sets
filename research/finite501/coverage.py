"""Cross-check the interval joins and dimension assumptions of the 401-to-501 extension.

This is a consistency check. Each stage still needs its own replay.
"""
import ast
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parent / "finite401"
STAGES = (425, 433, 441, 451, 461, 471, 501)


def constant(path, name):
    """Read a top-level literal without importing multiple modules of the same name."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    values = [stmt.value for stmt in tree.body if isinstance(stmt, ast.Assign)
              for target in stmt.targets if isinstance(target, ast.Name) and target.id == name]
    value, = values
    return ast.literal_eval(value)


def read(path):
    return json.loads(path.read_bytes())


def check_intervals():
    ladder = constant(ROOT / "stages/425/regions.py", "ladder")
    next_size = 401
    for bound in STAGES:
        here = ROOT if bound == 501 else ROOT / "stages" / str(bound)
        (marks, low, high), = constant(here / "regions.py", "regions")
        assert (marks, low, high) == (15, next_size, bound - 2), bound
        next_size = high + 2
        for name in ("bounds.py", "rates.json"):
            assert (here / name).read_bytes() == (BASE / name).read_bytes(), (bound, name)
        old = read(BASE / "lines.json")
        assert read(here / "lines.json")[:len(old)] == old, bound

        # The 425-stage ladder excludes at least k marks on its interval.
        # Every later dimension parameter must allow all remaining grounds.
        if bound > 425:
            dimension = constant(here / "check.py", "upper_n")
            for size in range(low, high + 1, 2):
                limits = [k - 1 for k, a, b in ladder if a <= size <= b]
                assert len(limits) == 1 and 15 <= limits[0] <= dimension, (size, limits)
        else:
            dimension = "unrestricted"
        print(f"{low}-{high}  dimension {dimension}")
    assert next_size == 501


def check_final_tree():
    # Modes 0 and 1 are elementary tests. Other modes index the concatenated
    # comparison lists, starting at 2.
    start = 2 + len(read(ROOT / "rates.json")) + len(read(ROOT / "lines.json"))
    gram_count = len(read(ROOT / "gram.json"))
    assert gram_count == 60
    counts = Counter()

    def visit(node, scale):
        if node == "skip":
            assert scale == 1
            counts["empty"] += 1
        elif node[0] == "fine":
            assert scale == 1 and len(node) == 9
            for sub in node[1:]:
                visit(sub, 2)
        elif len(node) == 3:
            assert scale == 1 and node[0] in (0, 1, 2)
            for sub in node[1:]:
                visit(sub, 1)
        else:
            mode, vector = node
            assert 0 <= mode < start + gram_count and isinstance(vector, list)
            counts["tested"] += 1
            counts["half"] += scale == 2
            counts["Gram"] += mode >= start

    visit(read(ROOT / "sizes.json"), 1)
    assert counts == dict(tested=3797, empty=101, half=1944, Gram=617), counts
    print("Final tree", dict(sorted(counts.items())))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    check_intervals()
    check_final_tree()
