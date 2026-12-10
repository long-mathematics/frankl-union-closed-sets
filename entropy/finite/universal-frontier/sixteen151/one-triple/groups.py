"""Shared 16-point one-triple model for a nonempty set of admissible orders."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
FRONT = HERE.parents[1]
sys.path.insert(0, str(FRONT / "sixteen149/one-triple"))
from model import ORDERS, rank
from fibers import rows as fiber_rows
from output_profiles import hull_rows
from local import group_rows, local_rows, count_rows, write_conic_model


def export(path, m, indices):
    if m not in (143,145,147) or not indices or len(set(indices)) != len(indices):
        raise ValueError("Expected a nonempty group at 143, 145, or 147.")
    if any(i not in range(len(ORDERS)) or ORDERS[i].count(1)<3 or max(ORDERS[i])>8 for i in indices):
        raise ValueError("Ineligible star order.")
    shared, fixed = group_rows(16, m, 1, indices, envelopes=True)

    def rows():
        yield from shared.values()
        yield from local_rows()
        yield from count_rows(4,0,m-18)
        yield from fiber_rows()
        yield from hull_rows(rank)
        # Every nontrivial missing block is disjoint from the isolated triple.
        # Of all one-point omissions exactly three remove a member of the triple.
        for b in range(8,17):
            for u in range(b,min(b+3,16)+1):
                variable = rank.W(3,b,u)
                terms = [(variable,1)]
                rhs = 3*int(b==15 and u==16) - 3*int(b==u==15)
                if u==b:
                    terms.append((rank.S(b),-1))
                yield terms,rhs
                yield [(v,-c) for v,c in terms],-rhs

    return write_conic_model(path,16,m,rows(),mark_masks=fixed,scalar_psd=True)


if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("members", type=int, choices=(143,145,147))
    parser.add_argument("indices", nargs="+", type=int)
    args = parser.parse_args()
    print(json.dumps(export(args.output,args.members,args.indices)))
