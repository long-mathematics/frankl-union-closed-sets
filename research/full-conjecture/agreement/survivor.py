"""Check the sign implications and possible closure failures in thirty.md."""
from itertools import product
import runpy
from pathlib import Path

base = runpy.run_path(str(Path(__file__).with_name("boundary.py")))
require, join = base["require"], base["join"]
old = (1, 1, 1, 2, 4, 16, 170, 204, 240, 255)
# Fix i=1. The last index is the full-base sentinel.
partner = (1, 1, 1, 1, 0, 0, 170, 204, 240, 255)
off = [(0, 0, 0, 1, 0, 0, 1, 0, b, 1) for b in (0, 1)]
bare = (1, 1, 1, 0, 0, 0, 8, 10, 12, 15)
slack = (1, 1, 1, 2, 0, 0, 10, 12, 12, 15)


def failures(new):
    result = set()
    for i, j, k in product(range(10), repeat=3):
        if i > j or (i == j != k and i != 9):
            continue
        if not join(old[i], old[j]) & ~old[k] and join(new[i], new[j]) & ~new[k]:
            result.add((i, j, k))
    for bit in (1, 2, 4):
        if bit < new[-1].bit_count():
            require(sum(1 if t & bit else -1 for m in new for t in base["rows"](m)) == 0)
    return result


for profile in off + [bare, slack]:
    require(not failures(profile))
bad = failures(partner)
require((3, 9, 6) in bad)
require(all(k == 6 and 3 in (i, j) and (i+j-3) in (0, 1, 2, 7, 8, 9)
            for i, j, k in bad))
print("Possible failed unions, indices from zero", sorted(bad))
counts = [0, 0, 0]
for signs in product((-1, 1), repeat=9):
    def score(profile):
        return sum(m.bit_count()*v for m, v in zip(profile, signs+(f,)))
    # For f < -9 no new score is positive. For f > 9 the old score is positive.
    for f in range(-9, 10):
        if score(old) > -2:
            continue
        require(score(partner) <= 0)
        if score(off[f % 2]) > 0:
            counts[0] += 1
            require(signs[3] > signs[7])
        if score(bare) > 0:
            counts[1] += 1
            require(signs[:3] == (1, 1, 1) and signs[6] == -1)
        if score(slack) > 0:
            counts[2] += 1
            require(score(old) == -2 and signs[:6] == (1, 1, 1, 1, -1, -1))
require(min(counts) > 0)
print("Positive sign cases for the three tests", counts)
