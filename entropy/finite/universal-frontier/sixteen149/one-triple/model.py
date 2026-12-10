"""One unique triple on three isolated components of a normalized 16-point order."""
from collections import defaultdict, Counter
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/"size139"))
from anchor_orbits import Orbits
from fibers import rows as fiber_rows
from local import rank, extension, partitions, count_rows, local_rows, write_conic_model
from star_orders import center_mask, marked_masks

TRIPLE = 7 << 13
ORDERS = list(partitions(16,13))


def equal(terms, rhs=0):
    yield terms, rhs
    yield [(v,-c) for v,c in terms], -rhs


def ineqs(parts, low, high, extra=(), *, members=149):
    if members not in (143,145,147,149) or not 0 <= low <= high <= members-18:
        raise ValueError("Expected a supported odd size and valid residual four-set interval.")
    assert sum(parts)==16 and parts.count(1)>=3 and max(parts)<=8
    group=Orbits(parts,TRIPLE)
    marks=marked_masks(parts)
    counts=Counter(m.bit_count() for m in marks)
    base=extension.model(16,members,1,())
    for a in range(3,17):
        base.eq([(rank.S(a),1)],'fixed-marks',a,bb=counts[a])
    yield from base.values()
    yield from local_rows()
    yield from count_rows(4,low,high)
    yield from fiber_rows()
    yield from extra
    centers=center_mask(parts)
    sizes=dict(group.profiles())
    active={s:w for s,w in sizes.items() if 3<=s.bit_count()<=14 and s not in marks
            and (s&centers).bit_count()>=3 and (s.bit_count()!=3 or s==TRIPLE)}
    byrank=defaultdict(list)
    joint=defaultdict(Counter)
    with_t=defaultdict(list)
    arcs=set()
    for s,w in active.items():
        key=("orbit",s)
        yield [(key,1)],w
        a=s.bit_count()
        byrank[a].append((key,-1))
        with_t[a,(s|TRIPLE).bit_count()].append((key,-1))
        for b in marks:
            joint[a,b.bit_count(),(b|s).bit_count()][key]-=1
        forced=[s|k for k in [*marks,TRIPLE]]
        for size,copies,h,start,_ in group.groups:
            for i in range(copies):
                center=start+size*i
                if s>>center&1:
                    forced.extend(s|(1<<l) for l in range(center+1,center+size))
        for t in forced:
            v=group.representative(t)
            if v!=s and v not in marks:arcs.add((s,v))
    yield [(("orbit",TRIPLE),-1)],-1
    for s,t in sorted(arcs):
        terms=[(("orbit",s),sizes[t])]
        if t in active:terms.append((("orbit",t),-sizes[s]))
        yield terms,0
    for a in range(3,15):
        yield from equal([(rank.F(a),1)]+byrank[a])
        for u in extension.union_sizes(16,a,3):
            yield from equal([(rank.k(a,3,u),1)]+with_t[a,u])
        for b in range(3,17):
            for u in extension.union_sizes(16,a,b):
                yield from equal([(rank.W(a,b,u),1)]+list(joint[a,b,u].items()))
    for size,copies,h,start,_ in group.groups:
        cg=sum(1<<(start+size*i)for i in range(copies));lg=cg*((1<<size)-2)
        cap_max=(members-1)//2-16
        for mask,cap in ((cg,cap_max),(lg,cap_max-4)):
            if mask:yield [(("orbit",s),(s&mask).bit_count())for s in active],mask.bit_count()*cap

def export(path,index,low=0,high=None,extra=(), *, members=149):
    if high is None:
        high = members-18
    p=ORDERS[index]
    return write_conic_model(path,16,members,ineqs(p,low,high,extra,members=members),mark_masks=marked_masks(p),scalar_psd=True)


if __name__ == "__main__":
    import argparse
    import json
    from output_profiles import hull_rows

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("index", type=int, choices=range(len(ORDERS)))
    parser.add_argument("--members", type=int, choices=(143,145,147,149), default=149)
    parser.add_argument("--four-counts", nargs=2, type=int)
    parser.add_argument("--avoidance", action="store_true")
    args = parser.parse_args()
    extra = list(hull_rows(rank))
    if args.avoidance:
        from avoidance import rows
        extra.extend(rows(args.index))
    low, high = args.four_counts or (0, args.members-18)
    print(json.dumps(export(args.output, args.index, low, high, extra=extra, members=args.members)))
