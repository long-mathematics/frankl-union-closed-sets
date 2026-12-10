"""Local inequalities for a four-triple loose path on at most 16 points.

Uses the sharp path bound 2D >= 0 on all other layers as a separate premise.
D(H) = sum_{A in H} (W(A) - 1093). Exterior size k costs 2D + 6(k-4)|H|.
"""

import json
from math import comb
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without -O or -OO.")

T = (7, 28, 112, 448)  # 123, 345, 567, 789
W = (164, 164, 328, 244, 389, 244, 328, 164, 164)
G = {0}
for t in T:
    G |= {x | t for x in G}
assert 511 in G and sum(W) == 2189
D = [sum(w for i, w in enumerate(W) if x >> i & 1) - 1093 for x in range(512)]


def check(node, k, target, yes=0, no=0):
    """Test each nonempty fiber at the given exterior size or larger."""
    if type(node) is list:
        i, left, right = node
        assert type(i) is int and 0 <= i < 9 and not (yes | no) >> i & 1
        return (check(left, k, target, yes | (1 << i), no)
                + check(right, k, target, yes, no | (1 << i)))
    den = node["den"]
    assert type(den) is int and den > 0
    must = {511} | {x | g for x in range(1, 512) if x & yes == x for g in G}
    ban = {1 << i for i in range(9) if no >> i & 1}
    if k == 0:
        # The only triples meeting the nine points are the four path edges.
        must |= G
        ban |= {x for x in range(1, 512) if x.bit_count() <= 3 and x not in T}
    else:
        ban.add(0)
        if k == 1:
            ban |= {1 << i for i in range(9)}
    assert not must & ban
    val = [den * (2*d + 6*(k-4)) for d in D]
    for mult, z, b, X in node["rows"]:
        assert type(mult) is int and mult > 0 and X and len(set(X)) == len(X)
        assert all(type(x) is int and 0 <= x < 512 for x in [z, b] + X)
        # A source forces z. Any two distinct sources force b.
        for i, x in enumerate(X):
            assert any(x | g == z for g in must | G)
            assert all(x | y == b for y in X[:i])
            val[x] += mult
        val[z] -= mult
        val[b] -= mult * (len(X)-1)
    lower = sum(val[x] for x in must)
    lower += sum(min(0, val[x]) for x in range(512) if x not in must | ban)
    assert lower >= den * target, (k, yes, no, lower, den, target)
    print("k", k, "yes/no masks", yes, no, "lower", lower, "/", den)
    return len(node["rows"])


def main():
    obj = json.loads(Path(__file__).with_name("p4_layers.json").read_text())
    rows = check(obj["base"], 0, 8024)
    rows += check(obj["low"], 1, 1102)
    rows += check(obj["impure"], 3, -16)
    # A strict counterexample would have total <= -2189 when r <= 7.
    # At most three pure exterior triples, by FC(3,7)=4.
    for pure in range(4):
        lower = 8024 - 6 * 512 * pure - 16 * (comb(7, 3)-pure)
        assert lower > -2189
    print("PASS", rows, "rows, minimum contradiction gap", lower+2189)


if __name__ == "__main__":
    main()
