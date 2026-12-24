"""Integer check for a free seven after any two erasures on fifteen points."""
from collections import Counter
from math import comb
from pathlib import Path
import json
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from check import local, system, prices


def inside_score():
    return local.line(*[((100*j-487)*comb(13, j), local.pair((13,), 0, j))
                        for j in range(3, 14)])


def outside_score():
    return {i: 100*i-487 for i in range(1, 14)}


def outside_rows():
    # The variables are probabilities of ranks given a nonempty exterior.
    yield local.line((10, ()), (-383, 12))
    yield local.line((1, ()), (-383, 13))
    for sign in (1, -1):
        yield local.line((-sign, ()), *[(sign, i) for i in range(1, 14)])
    for a in range(1, 13):
        r = 13-a
        need = 7-a+local.FREE[a]
        if need <= 0:
            continue

        def extension(u, start, required):
            return local.line((required*comb(r, u), a),
                              *[(-comb(r-i, u-i)*comb(a+i, i), a+i)
                                for i in range(start, u+1)])

        for j in range(1, need+1):
            yield extension(r-need+j, 1, 2**j-1)
        for b in range(max(a+1, 7), 13):
            low = local.MINIMUM[b-6]
            if low > a:
                yield extension(b-a, low-a, 1)


def check(name, objective, rows, target):
    weights = dict(json.loads((here / f"{name}.json").read_text()))
    scale = 10**15
    result = Counter({a: scale*b for a, b in objective.items()})
    used = 0
    for j, row in enumerate(rows):
        w = weights.pop(j, 0)
        assert type(w) is int and w >= 0
        if w:
            used += 1
            for key, v in row.items():
                assert type(v) is int
                result[key] += w*v
    assert not weights
    lower = result[()] + sum(min(0, v) for key, v in result.items() if key)
    print(name, used, lower, "/", scale)
    assert lower > target*scale


if __name__ == "__main__":
    check("inside", inside_score(), system(prices, (13,), 7, True), 152500)
    check("outside", outside_score(), outside_rows(), 0)
    assert 152500-(1300-487) > (650-487)*928
    print("A free seven in every thirteen points of the restricted minimum")
