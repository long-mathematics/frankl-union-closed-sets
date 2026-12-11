"""Entropy from revealing two coordinates and exact moments of their degrees and overlap."""
from collections import defaultdict
from functools import cache
from itertools import chain
from math import comb
from pathlib import Path
import sys

from anchor import anchor_rows, equality
from ground19 import (constraints, count_rows, extension, group_rows, hull_rows, leaf_rows, local_rows,
                      marked_masks, partitions, rank, weights, write_conic_model)
from comparable import locked_base as locked_two
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "ground18"))
from entropy_gain import locked_base as locked_one


@cache
def original(n, residual):
    return rank.entropy(n, residual)


def improvement(x, y, n, members, locked):
    """Replace the scalar contribution on the reserved prefix by its exact union entropy."""
    residual = members - n - 2
    k = (members - 1) // 2 - n
    q = residual - k
    out_lower = sum(v * rank.logs(residual**2, v)[0] for v in y if v)
    in_upper = sum(v * rank.logs(residual, v)[1] for v in x if v)
    scalar_upper = (1618034 * q * in_upper + 999999) // 1000000
    return locked(n, residual) - original(n, residual) + out_lower - scalar_upper


@cache
def single_gain(n, members, low, high):
    residual = members - n - 2
    k = (members - 1) // 2 - n
    gains = []
    for d in range(low, high + 1):
        absent = (residual - d)**2
        prefix = improvement((d, residual-d), (absent, residual**2-absent), n, members, locked_one)
        already = (448 * rank.LOG * (k - d) + 99) // 100
        gains.append((prefix - already) // rank.LOG)
    return max(0, min(gains))


@cache
def profiles(n, members, low, high):
    """For every possible pair of column degrees, enumerate the permitted overlaps."""
    residual = members - n - 2
    k = (members - 1) // 2 - n
    table = {}
    for a in range(low, high + 1):
        for b in range(a, high + 1):
            for c in range(max(0, a + b - residual), a + 1):
                if a + b - 2*c < 3:
                    continue
                x = (residual-a-b+c, a-c, b-c, c)
                both = x[0]**2
                left, right = (residual-b)**2-both, (residual-a)**2-both
                y = (both, left, right, residual**2-both-left-right)
                prefix = improvement(x, y, n, members, locked_two)
                already = (448 * rank.LOG * (2*k-a-b) + 99) // 100
                table[a,b,c] = (prefix - already) // rank.LOG
    return table


def degree_rows(n, members, low, high):
    k = (members - 1) // 2 - n
    yield [(rank.F(a),-a) for a in range(4,n-1)], -n*low
    yield [(rank.F(a),a) for a in range(4,n-1)], (n-1)*k+high
    for a in range(4,n-1):
        for outside in (False,True):
            terms = [(rank.k(a,b,u),-(u-a if outside else a+b-u))
                     for b in range(4,n-1) for u in extension.union_sizes(n,a,b)]
            yield terms + [(rank.F(a),low*(n-a if outside else a))], 0


def moment_rows(n, members, low, high, threshold):
    equations = defaultdict(list)
    for (a,b,c), score in profiles(n,members,low,high).items():
        if score >= threshold:
            continue
        key = ("two-point",a,b,c)
        for j, value in enumerate([1,c,c*c,a+b,(a+b)*c,2*a*b,a*a+b*b]):
            equations[j].append((key,value))
    for a in range(4,n-1):
        f = rank.F(a)
        equations[1].append((f,-comb(a,2)))
        equations[3].append((f,-(n-1)*a))
        for b in range(4,n-1):
            for u in extension.union_sizes(n,a,b):
                intersection = a+b-u
                z = rank.k(a,b,u)
                for j, value in [(2,comb(intersection,2)), (4,(a-1)*intersection),
                                 (5,a*b-intersection), (6,(n-1)*intersection)]:
                    equations[j].append((z,-value))
    for j in range(7):
        yield from equality(equations[j], comb(n,2) if j == 0 else 0)


def export(path, n, members, degree_low, degree_high, qlow, qhigh, threshold=None, large=False):
    """Without a threshold, bound the minimum degree and omit the four-set anchor."""
    residual = members-n-2
    k = (members-1)//2-n
    if not 2 <= degree_low <= degree_high <= k or not 0 <= qlow <= qhigh <= residual:
        raise ValueError("Unexpected minimum degree or four-count range")
    if threshold is not None and (not qlow or degree_high != k):
        raise ValueError("The pair test needs a four-set and must cover all point degrees")
    index = len(list(partitions(n,n-3))) - 1
    cells = weights(rank)
    if threshold is None:
        value = single_gain(n,members,degree_low,degree_high)
    else:
        value = threshold if large else 0
    penalty = [(rank.S(n),(4.48*n*k+value)/residual**2)]
    penalty.extend((rank.F(a),-4.48*a/residual**2) for a in range(3,n-1))
    if threshold is not None and not large:
        penalty.extend((("two-point",a,b,c),score/(comb(n,2)*residual**2))
                       for (a,b,c), score in profiles(n,members,degree_low,degree_high).items()
                       if score < threshold)
    src = group_rows(n,members,0,[index],True)[0]
    rows = chain(src.values(),local_rows(),hull_rows(rank),
                 leaf_rows(rank,extension.caps(n,0),n,members,range(4,8)),
                 count_rows([index],n,residual,qlow,qhigh),constraints(rank,extension,n,cells),
                 degree_rows(n,members,degree_low,degree_high))
    marks = marked_masks((1,)*n)
    if threshold is not None:
        if not large:
            rows = chain(rows,moment_rows(n,members,degree_low,degree_high,threshold))
        tagged = {rank.W(a,4,u) for a in range(3,n-1) for u in extension.union_sizes(n,a,4)}
        original_rows = rows
        rows = chain((([(v,c) for v,c in terms if v not in tagged],rhs)
                      for terms,rhs in original_rows),anchor_rows(n,members))
        marks = marks+[15]
    return write_conic_model(path,n,members,rows,mark_masks=marks,scalar_psd=True,
                             resolved_outputs=cells,entropy_penalty=penalty)
