"""Write an exact binary closure model with a variable for each subset and marked point."""

import argparse
from pathlib import Path


def bits(s):
    while s:
        i = s & -s
        yield i
        s ^= i


def write_model(path, n, minimum, known, *, maximum_point=None, minimum_members=None):
    if maximum_point is not None and not 0 <= maximum_point < n:
        raise ValueError("maximum point must label a ground point")
    if minimum_members is not None and (not known or minimum_members < 151):
        raise ValueError("a stronger member bound requires the known fifteen-point bounds")
    top = (1 << n) - 1

    # Short names also work with fixed-format MPS readers.
    def cell(s, i):
        return f"{s:x}_{i.bit_length() - 1:x}"

    with path.open("w") as out:
        out.write("NAME          Closure\nROWS\n N  OBJ\n")
        for i in bits(top):
            sense = "E" if maximum_point == i.bit_length() - 1 else "L"
            out.write(f" {sense}  R{i:x}\n")
        if known:
            out.write(" G  MLO\n L  MHI\n G  SM5\n G  SM6\n")
        for s in range(1, top + 1):
            out.write(f" L  G{s:x}\n")
            for i in bits(s):
                out.write(f" L  H{cell(s, i)}\n")
        out.write("COLUMNS\n")

        def column(name, entries):
            for row, value in entries:
                out.write(f"    {name:<8}  {row:<8}  {value}\n")

        for s in range(top + 1):
            entries = [(f"R{i:x}", 1 if s & i else -1) for i in bits(top)]
            if known:
                entries += [("MLO", 1), ("MHI", 1)]
                if 3 <= s.bit_count() <= 5:
                    entries.append(("SM5", 1))
                if 3 <= s.bit_count() <= 6:
                    entries.append(("SM6", 1))
            if s:
                entries.append((f"G{s:x}", -1))
                entries.extend((f"H{cell(s, i)}", 1) for i in bits(s))
            column(f"X{s:x}", entries)
        for s in range(1, top + 1):
            for i in bits(s):
                entries = [(f"G{s:x}", 1), (f"H{cell(s, i)}", -s.bit_count())]
                entries.extend((f"H{cell(s | b, i)}", 1) for b in bits(top ^ s))
                column(f"V{cell(s, i)}", entries)
        out.write("RHS\n")
        column("rhs", [(f"R{i:x}", -1) for i in bits(top)])
        if known:
            column("rhs", [("MLO", minimum_members or 151), ("MHI", 11605), ("SM5", 30), ("SM6", 55)])
        column(
            "rhs",
            (
                (f"G{s:x}", s.bit_count() - 1)
                for s in range(1, top + 1)
                if s.bit_count() > 1
            ),
        )
        out.write("BOUNDS\n")
        for s in range(top + 1):
            x = f"X{s:x}"
            if s in (0, top) or (minimum and s == (1 << minimum) - 1):
                out.write(f" FX bnd       {x:<8}  1\n")
            elif s.bit_count() < (minimum or 3):
                out.write(f" FX bnd       {x:<8}  0\n")
            else:
                out.write(f" BV bnd       {x}\n")
        for s in range(1, top + 1):
            for i in bits(s):
                out.write(f" BV bnd       V{cell(s, i)}\n")
        out.write("ENDATA\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("n", type=int, choices=range(3, 16))
    p.add_argument("output", type=Path)
    p.add_argument("--minimum", type=int)
    p.add_argument("--known-bounds", action="store_true")
    p.add_argument("--maximum-point", type=int, help="require this labelled point to occur in (m-1)/2 sets")
    p.add_argument("--minimum-members", type=int, help="strengthen the known fifteen-point lower bound")
    a = p.parse_args()
    if a.known_bounds and a.n != 15:
        p.error("archived bounds require fifteen points")
    if a.minimum and not 3 <= a.minimum <= a.n:
        p.error("invalid minimum")
    write_model(a.output, a.n, a.minimum, a.known_bounds,
                maximum_point=a.maximum_point, minimum_members=a.minimum_members)
