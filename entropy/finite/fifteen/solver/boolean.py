"""Generate a compact DIMACS search for a strict union-closed counterexample."""

import argparse
from pathlib import Path
from tempfile import TemporaryFile
from shutil import copyfileobj


class CNF:
    def __init__(self, stream, members):
        self.stream = stream
        self.variables = members
        self.clauses = 0

    def var(self):
        self.variables += 1
        return self.variables

    def clause(self, *literals):
        self.stream.write((" ".join(map(str, literals)) + " 0\n").encode())
        self.clauses += 1

    def adder(self, xs):
        # Parity and carry of two or three bits.
        parity, carry = self.var(), self.var()
        for values in range(1 << len(xs)):
            forbidden = [(-x if values >> i & 1 else x) for i, x in enumerate(xs)]
            self.clause(*forbidden, parity if values.bit_count() % 2 else -parity)
        if len(xs) == 2:
            a, b = xs
            self.clause(-a, -b, carry)
            self.clause(a, -carry)
            self.clause(b, -carry)
        else:
            a, b, c = xs
            for x, y in ((a, b), (b, c), (a, c)):
                self.clause(-x, -y, carry)
                self.clause(x, y, -carry)
        return parity, carry

    def sum_bits(self, numbers):
        buckets = [[] for _ in range(max(map(len, numbers), default=1))]
        for number in numbers:
            for j, x in enumerate(number):
                if x is not None:
                    buckets[j].append(x)
        output = []
        for j, column in enumerate(buckets):
            while len(column) >= 2:
                width = min(3, len(column))
                digit, carry = self.adder(column[-width:])
                del column[-width:]
                column.append(digit)
                if j + 1 == len(buckets):
                    buckets.append([])
                buckets[j + 1].append(carry)
            output.append(column[0] if column else None)
        return output

    def strictly_less(self, left, right):
        # A witness bit is the highest differing position, with left=0 and right=1.
        witnesses = []
        for i in range(len(right)):
            if right[i] is None:
                continue
            witness = self.var()
            witnesses.append(witness)
            self.clause(-witness, right[i])
            if i < len(left) and left[i] is not None:
                self.clause(-witness, -left[i])
            for j in range(i + 1, max(len(left), len(right))):
                a = left[j] if j < len(left) else None
                b = right[j] if j < len(right) else None
                if a is not None:
                    self.clause(-witness, -a, *([b] if b is not None else []))
                if b is not None:
                    self.clause(-witness, -b, *([a] if a is not None else []))
        self.clause(*witnesses)


def subset_bits(mask):
    while mask:
        b = mask & -mask
        yield b
        mask ^= b


def encode_closure(cnf, n):
    # If S is absent, one point in S must be absent from every present subset.
    # v[S,i] may be chosen as the indicator that a selected subset of S covers i.
    cover = [{} for _ in range(1 << n)]
    for s in range(1, 1 << n):
        for i in subset_bits(s):
            v = cnf.var()
            cover[s][i] = v
            cnf.clause(-(s + 1), v)
            for bit in subset_bits(s ^ i):
                cnf.clause(-cover[s ^ bit][i], v)
        cnf.clause(s + 1, *(-v for v in cover[s].values()))


def cardinalities(cnf, n):
    nodes = [[s + 1] for s in range(1 << n)]
    degrees = []
    for _ in range(n):
        degrees.append(cnf.sum_bits(nodes[1::2]))
        nodes = [cnf.sum_bits(nodes[j : j + 2]) for j in range(0, len(nodes), 2)]
    return nodes[0], degrees


def pin_count(cnf, bits, value):
    for i, v in enumerate(bits):
        if v is not None:
            cnf.clause(v if value >> i & 1 else -v)
        elif value >> i & 1:
            cnf.clause()
    if value >> len(bits):
        cnf.clause()


def generate(n, output, minimum=None, size=None):
    with TemporaryFile() as tmp:
        cnf = CNF(tmp, 1 << n)
        cnf.clause(1)  # adjoining the empty set preserves strict failure
        cnf.clause(1 << n)  # nonempty ground is the union
        if minimum is not None:
            anchor = (1 << minimum) - 1
            cnf.clause(anchor + 1)
            for s in range(1, 1 << n):
                if s.bit_count() < minimum:
                    cnf.clause(-(s + 1))
        encode_closure(cnf, n)
        total, degrees = cardinalities(cnf, n)
        if size is not None:
            pin_count(cnf, total, size)
        for degree in degrees:
            cnf.strictly_less([None] + degree, total)
        tmp.seek(0)
        with output.open("wb") as out:
            out.write(f"p cnf {cnf.variables} {cnf.clauses}\n".encode())
            copyfileobj(tmp, out)
    print(f"{n} points, {cnf.variables} Boolean variables, {cnf.clauses} clauses")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, choices=range(1, 17))
    parser.add_argument("output", type=Path)
    parser.add_argument(
        "--minimum", type=int, help="fix smallest nonempty member size and an anchor"
    )
    parser.add_argument(
        "--size", type=int, help="fix total size including empty and top"
    )
    args = parser.parse_args()
    if args.minimum is not None and not 1 <= args.minimum <= args.n:
        parser.error("minimum is outside the ground set")
    if args.size is not None and not 2 <= args.size <= 1 << args.n:
        parser.error("size is impossible")
    generate(args.n, args.output, args.minimum, args.size)
