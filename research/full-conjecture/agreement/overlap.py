"""Joint sign restrictions from the eleven profiles at W=32."""
from ast import literal_eval
from itertools import product
from pathlib import Path


def require(condition):
    if not condition:
        raise ValueError("unexpected profile or sign")


def traces(mask):
    return [i for i in range(8) if mask >> i & 1]


def signs(mask):
    return tuple(sum(1 if t & pair in (0, pair) else 0
                     for t in traces(mask)) for pair in (3, 5, 6, 7))


def options(labels, parities):
    # There are q-1-len(labels) full nonempty bases.
    multiplicities = [sum(t in traces(l) for l in labels)-1-len(labels)+(t == 0)
                      for t in range(8)]
    require(multiplicities == [-6, -4, -4, -5, -4, -5, -5, -6])
    counts = list(map(signs, labels))
    profiles = set()
    for parity in parities:
        for eps in product((-1, 1), repeat=len(labels)):
            # f is the signed sum over full bases only.
            defective = sum(e*l.bit_count() for e, l in zip(eps, labels))
            f = (-2-defective)//8
            f -= (f - (parity-1-len(labels))) % 2
            slack = -(8*f+defective)//2
            require(1 <= slack <= 8)
            margins = tuple(-1+c*f+sum(e*r[j] for e, r in zip(eps, counts))
                            for j, c in enumerate(signs(255)))
            require(sum(margins[:3]) == 2*margins[3]-1-2*slack)
            # The next smaller admissible f drops every pair score by eight.
            require(max(margins[:3]) < 8)
            if max(margins[:3]) > 0:
                profiles.add(margins+(slack,))
    return sorted(profiles)


for mask in range(256):
    rows = traces(mask)
    if all((a | (b & i)) in rows for a, b, i in product(rows, rows, (1, 2, 4))):
        r = sum(2*t.bit_count()-3 for t in rows)
        cost = sum(abs(2*c-len(rows)) for c in signs(mask)[:3])
        require(11*cost <= 9*(8-len(rows))+8*r)


replay = Path(__file__).resolve().parents[1]/"deletion-transport"/"replacement_checks.txt"
lines = [line for line in replay.read_text().splitlines() if line.startswith("(")]
require(len(lines) == 11)
for i, line in enumerate(lines, 1):
    labels, parities = literal_eval(line.replace(") [", "), ["))
    print(i, options(labels, parities))
