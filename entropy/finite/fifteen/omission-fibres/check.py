"""Replay the physical-size and degree exclusions for small omission families."""
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool


HERE = Path(__file__).resolve().parent


def encode(k, j, b=None, size=33, cap=17, budget=13):
    top = (1 << k)-1
    p = 1 << (k-2)
    t = 1 << (k-1)
    formula = CNF()
    ids = IDPool(start_from=top+2)
    formula.extend([[1], [top+1]])

    def count(encoder, terms, bound):
        formula.extend(encoder(list(terms), bound, vpool=ids, encoding=EncType.seqcounter))

    for a, partner in combinations(range(top+1), 2):
        union = a | partner
        if union not in (a, partner, top):
            formula.append([-a-1, -partner-1, union+1])
    section_degree = cap-j if b is None else b
    for offset, number in ((0, size-cap-section_degree), (p, section_degree), (t, cap-j), (p+t, j)):
        count(CardEnc.equals, range(offset+1, offset+p+1), number)
    for i in range(k-2):
        count(CardEnc.atmost, (a+1 for a in range(top+1) if a >> i & 1), cap)
        if b is not None:
            count(CardEnc.atmost, (a+1 for a in range(top+1) if a >> i & 1 and not (a & t)), b)
        # The two marks are maximal in both reductions.
        formula.append([a+1 for a in range(top+1) if not (a >> i & 1) and a >> (i+1) == top >> (i+1)])
    for i, h in combinations(range(k), 2):
        formula.append([a+1 for a in range(top+1) if ((a >> i) ^ (a >> h)) & 1])

    # A block has physical size at least 1 plus the number of its true bits.
    bits = [[ids.id() for _ in range(3)] for _ in range(k)]
    for row in bits:
        for low, high in zip(row, row[1:]):
            formula.append([-high, low])
    count(CardEnc.atmost, (x for row in bits for x in row), budget-k)
    for mask in range(1, top+1):
        indices = [i for i in range(k) if mask >> i & 1]
        d = len(indices)
        if d >= 4:
            continue
        # Forbid every maximal allocation giving a physical row of size at most three.
        for extras in product(range(4-d), repeat=d):
            if sum(extras) == 3-d:
                formula.append([-mask-1] + [bits[i][extra] for i, extra in zip(indices, extras)])
    return formula


def cases():
    for k in (6, 7):
        for j in range(k-1, 10):
            yield f"p13-k{k}-j{j}.cnf", (k, j, None, 33, 17, 13)
        for b in range(7, 17-k+2):
            for j in range(k-1, 17-b+1):
                yield f"n31-h17-r13-s4-k{k}-b{b}-j{j}.cnf", (k, j, b, 31, 17, 13)
        for b in range(8, 18-k+2):
            for j in range(k-1, 18-b+1):
                yield f"n33-h18-r13-s4-k{k}-b{b}-j{j}.cnf", (k, j, b, 33, 18, 13)
    yield "n15-h8-r12-s4-k5-b4-j4.cnf", (5, 4, 4, 15, 8, 12)


def verify_witnesses():
    examples = [
        ([4,3,3,1,1], {0,1,12,13,14,15,17,18,19,22,23,27,29,30,31}, 12,15,9),
        ([2,3,2,1,1,4], {0,3,5,6,7,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,
                          55,56,57,58,59,60,61,62,63}, 13,30,17),
    ]
    for weights, masks, budget, number, degree in examples:
        sizes = [sum(w for i, w in enumerate(weights) if a >> i & 1) for a in masks if a]
        maximum = max(sum(bool(a >> i & 1) for a in masks) for i in range(len(weights)))
        if not (sum(weights) == budget and len(masks) == number and 0 in masks and min(sizes) == 4
                and maximum == degree and all(a | b in masks for a in masks for b in masks)):
            raise ValueError(f"Invalid {number}-member witness")


def main():
    verify_witnesses()
    expected = dict(line.split() for line in (HERE / "cnf.sha256").read_text().splitlines())
    inputs = list(cases())
    if set(expected.values()) != {name for name, args in inputs}:
        raise ValueError("CNF manifest differs from expected case coverage")
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for name, args in inputs:
            cnf, proof = root / name, root / "current.drat"
            encode(*args).to_file(str(cnf))
            digest = sha256(cnf.read_bytes()).hexdigest()
            if expected.get(digest) != name:
                raise ValueError(f"CNF checksum differs for {name}")
            result = subprocess.run(["kissat", "--quiet", str(cnf), str(proof)], stdout=subprocess.DEVNULL)
            if result.returncode != 20:
                raise RuntimeError(f"Kissat returned {result.returncode} on {name}")
            verify = subprocess.run(["drat-trim", str(cnf), str(proof)], capture_output=True, text=True)
            if verify.returncode != 0 or "s VERIFIED" not in verify.stdout.splitlines():
                raise ValueError(f"DRAT verification failed on {name}")
            proof.unlink()
            print(f"{name} verified", flush=True)


if __name__ == "__main__":
    main()
