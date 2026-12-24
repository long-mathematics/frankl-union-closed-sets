"""Replay local count and incidence bounds in larger intervals."""
from collections import Counter
from math import comb
from pathlib import Path
import hashlib
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
base = here.parent
for filename, digest in (
    ("interior.py", "6a9022a6291136c72738ec827beed0f1eb064f082f102b3c30399aa3da3f01cf"),
    ("prices.json", "5d016db05a5f6d627bb9309571cf3728135067aaa6441146d24bd799b4986d54"),
):
    assert hashlib.sha256((base / filename).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(base))
import interior as local

# Only use unconditional free-size guarantees through the largest tested size.
local.FREE = (0, 1, 2, 2, 3, 4, 4, 4) + (5,) * 8
local.MINIMUM = (0, 3, 6, 7, 9, 10, 11, 12, 13)
prices = local.load()


def system(prices, path, t, limited=False):
    # As in interior.system, with the root size and hitting number variable.
    n = path[-1]
    P = local.pair(path)
    if n < local.MINIMUM[t]:
        yield {P: 1}
        return
    yield from local.transitions(path)
    yield local.line((comb(n, 3), local.pair(path, 0, 3)), (-(n//2), P))
    if limited:
        for a, bound in [(3, 3), (4, 68)]:
            if a < n:
                yield local.line((comb(n, a), local.pair(path, 0, a)), (-bound, P))
    for a, b, h in local.pairs(n-1):
        v = local.pair(path, a, b, h)
        for i in (a, b):
            yield local.line((1, v), (-1, local.pair(path, 0, i)))
            yield local.line((1, v), (-1, local.pair(path, i, a+b-h, i)))
        yield local.line((1, v), (-1, P))
    yield from local.restrictions(path, t)
    yield from local.extensions(path, t, prices)
    if t > 2:
        for i in local.ranks(n-1):
            yield from system(prices, path+(i,), t-1, limited)


def objective(n, volume):
    return local.line(*[((j if volume else 1)*comb(n, j), local.pair((n,), 0, j))
                        for j in range(3, n+1)])


def verify(n, k, volume, target):
    weights = dict(json.loads((here / f"weights-{n}.json").read_text()))
    scale = 10**15
    result = Counter({a: scale*b for a, b in objective(n, volume).items()})
    used = 0
    for j, row in enumerate(system(prices, (n,), n-k+1)):
        w = weights.pop(j, 0)
        assert type(w) is int and w >= 0
        if w:
            used += 1
            for key, v in row.items():
                assert type(v) is int
                result[key] += w*v
    assert not weights
    lower = result[()] + sum(min(0, v) for key, v in result.items() if key)
    assert lower > (target-1)*scale
    cost = n if volume else 1
    print(n, k, "incidences" if volume else "rows", used, lower, "/", scale,
          "before adjoining at least", target-cost)


if __name__ == "__main__":
    verify(12, 6, True, 6300)
    verify(13, 7, False, 546)
    verify(14, 7, True, 12125)
    verify(15, 8, False, 957)
