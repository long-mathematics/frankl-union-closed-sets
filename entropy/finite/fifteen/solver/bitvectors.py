"""Encode a counterexample on n points as one bit vector indexed by subsets."""

import argparse
from pathlib import Path


def write_model(path, n):
    width = 1 << n
    sort = f"(_ BitVec {width})"
    full = (1 << width) - 1
    with path.open("w") as out:

        def emit(line):
            print(line, file=out)

        def name(identifier, expression):
            emit(f"(define-fun {identifier} () {sort} {expression})")
            return identifier

        def literal(value):
            return "#x" + format(value, f"0{width // 4}x")

        emit("(set-logic QF_BV)")
        emit(f"(declare-fun family () {sort})")
        zero = name("zero", literal(0))
        steps, masks = [], []
        for i in range(n):
            stride = 1 << i
            steps.append(name(f"s{i}", literal(stride)))
            # In every block of length 2*stride, the upper half contains i.
            high = (full // ((1 << stride) + 1)) << stride
            masks.append(name(f"m{i}", literal(high)))

        def cardinality(value, prefix):
            # Each field sums two adjacent fields. Their sum fits in the new field.
            for j, (shift, mask) in enumerate(zip(steps, masks)):
                low = f"(bvnot {mask})"
                left = f"(bvand {low} {value})"
                right = f"(bvlshr (bvand {mask} {value}) {shift})"
                value = name(f"{prefix}_{j}", f"(bvadd {left} {right})")
            return value

        total = cardinality("family", "size")
        generated = literal(full)
        for i, mask in enumerate(masks):
            occupied = name(f"has{i}", f"(bvand family {mask})")
            degree = cardinality(occupied, f"deg{i}")
            emit(f"(assert (bvult (bvadd {degree} {degree}) {total}))")
            # Propagate upwards along each other coordinate from a selected subset
            # containing i. Clearing the destination bit first prevents block wrap.
            covered = occupied
            for j in range(n):
                if i == j:
                    continue
                source = f"(bvand {covered} (bvnot {masks[j]}))"
                covered = name(
                    f"up{i}_{j}", f"(bvor {covered} (bvshl {source} {steps[j]}))"
                )
            generated = name(
                f"union{i}", f"(bvand {generated} (bvor (bvnot {mask}) {covered}))"
            )
        emit(f"(assert (= (bvand {generated} (bvnot family)) {zero}))")
        anchors = name("anchors", literal(1 | (1 << (width - 1))))
        emit(f"(assert (= (bvand family {anchors}) {anchors}))")
        emit("(check-sat)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, choices=range(2, 16))
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    write_model(args.output, args.n)
