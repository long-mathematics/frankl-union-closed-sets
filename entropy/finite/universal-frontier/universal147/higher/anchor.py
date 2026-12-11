"""Distinguish a four-set in the antichain column order."""
from collections import defaultdict
from itertools import chain
from math import comb
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "ground19"))
from ground19 import constraints, count_rows, extension, group_rows, hull_rows, leaf_rows, local_rows
from ground19 import marked_masks, partitions, rank, weights, write_conic_model


def equality(terms, rhs=0):
    yield terms, rhs
    yield [(v,-c) for v,c in terms], -rhs


def anchor_rows(n, members):
    """Residual orbit populations by rank and intersection with a known four-set."""
    axes = defaultdict(list)
    byrank = defaultdict(list)
    keys = {}
    for a in range(4, n - 1):
        for t in range(max(0, a + 4 - n), min(a, 4) + 1):
            key = ("anchor-pop", a, t)
            keys[a,t] = key
            byrank[a].append((key,-1))
            axes["in"].append((key,t))
            axes["out"].append((key,a-t))
            yield [(key,1)], comb(4,t) * comb(n-4,a-t)
    yield [(keys[4,4],-1)], -1
    k = (members-1)//2 - n
    yield axes["in"], 4*k
    yield axes["out"], (n-4)*k
    for a in range(3, n-1):
        yield from equality([(rank.F(a),1), *byrank[a]])
        for u in extension.union_sizes(n,a,4):
            w = rank.W(a,4,u)
            t = a+4-u
            actual = keys.get((a,t))
            yield from equality([(w,1)] + ([(actual,-1)] if actual is not None else []))
            yield [(w,2 if a==4 else 1),(rank.k(a,4,u),-1)], int(a==u==4)
            if actual is not None and t != 4 and u <= n-2:
                yield [(actual,1),(keys[u,4],-comb(4,t))],0


def export(path, n, members, low, high):
    if low < 1:
        raise ValueError("The anchor needs at least one four-set")
    residual = members-n-2
    k = (members-1)//2-n
    parts = (1,)*n
    idx = len(list(partitions(n,n-3)))-1
    base, _ = group_rows(n,members,0,[idx],True)
    cells = weights(rank)
    penalty = [(rank.S(n),4.48*n*k/residual**2)]
    penalty.extend((rank.F(a),-4.48*a/residual**2) for a in range(3,n-1))
    original = chain(base.values(),local_rows(),hull_rows(rank),
                     leaf_rows(rank,extension.caps(n,0),n,members,range(4,8)),
                     count_rows([idx],n,residual,low,high),constraints(rank,extension,n,cells))
    # W with second rank four originally counted zero marked rows; use this block
    # for pair moments against the extra known member, leaving F and S unchanged.
    tagged = {rank.W(a,4,u) for a in range(3,n-1) for u in extension.union_sizes(n,a,4)}
    rows = chain((([(v,c) for v,c in terms if v not in tagged],b) for terms,b in original), anchor_rows(n,members))
    return write_conic_model(path,n,members,rows,mark_masks=marked_masks(parts)+[15],scalar_psd=True,
                             resolved_outputs=cells,entropy_penalty=penalty)
