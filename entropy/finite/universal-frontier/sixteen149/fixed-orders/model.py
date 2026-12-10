"""A normalized triple-free 16-point family, optionally with a distinguished four-set."""
from collections import Counter, defaultdict
from pathlib import Path
import sys

FRONTIER = Path(__file__).resolve().parents[2]
STRESS = FRONTIER / "marked/stress149"
sys.path[:0] = [str(STRESS), str(FRONTIER / "size139")]
from four_sets import center_mask, extension, marked_masks, orbit_rows, profiles, rank, write_conic_model
from star_orders import partitions
from anchor_orbits import Orbits

sys.path.insert(0,str(FRONTIER / "sixteen149"))
from local import local_rows, count_rows
ORDERS = list(partitions(16, 13))


def equality(terms, bound=0):
    yield terms, bound
    yield [(k, -v) for k, v in terms], -bound


def placements(parts):
    centers = center_mask(parts)
    return {s:w for s,w in profiles(parts) if s.bit_count() == 4 and (s & centers).bit_count() >= 3}


def base_rows(parts, lo, hi, *, members=149):
    if members not in (143, 145, 147, 149) or not 0 <= lo <= hi <= members - 18:
        raise ValueError("Expected a tested member count and a four-set interval inside the residual size.")
    marks = set(marked_masks(parts))
    counts = Counter(s.bit_count() for s in marks)
    base = extension.model(16, members, 0, ())
    for b in range(3, 17):
        base.eq([(rank.S(b),1)], "mark-count", b, bb=counts[b])
    yield from base.values()
    yield from count_rows(4,lo,hi)
    centers = center_mask(parts)
    pops = list(profiles(parts))
    for s,_ in pops:
        if 4<=s.bit_count()<=14 and s not in marks and (s&centers).bit_count()<3:
            yield [(("orbit",s),1)], 0
    for _,row in orbit_rows(parts,rank,extension.union_sizes,4,members=members,populations=pops):
        yield row
    yield from local_rows()


def refined_rows(parts, anchor, *, members=149):
    center_cap = (members - 1) // 2 - 16
    coarse = Orbits(parts,0)
    group = Orbits(parts,anchor)
    sizes = dict(group.profiles())
    marks = set(marked_masks(parts))
    centers = center_mask(parts)
    active = {s:w for s,w in sizes.items() if 4<=s.bit_count()<=14 and s not in marks and (s&centers).bit_count()>=3}
    assert active[anchor] == 1
    partners = defaultdict(list)
    splits = defaultdict(list)
    arcs = set()
    promotions = []
    i = 0
    for size in parts:
        promotions.extend((1<<i, 1<<(i+j)) for j in range(1,size))
        i += size
    for s,w in active.items():
        key = ("refined",s)
        yield [(key,1)], w
        splits[coarse.representative(s)].append((key,-1))
        partners[s.bit_count(),(s|anchor).bit_count()].append((key,-1))
        targets = [s|k for k in [*marks,anchor]]
        targets.extend(s|l for c,l in promotions if s&c)
        for image in targets:
            t = group.representative(image)
            if t!=s and t not in marks:
                arcs.add((s,t))
    yield [(("refined",anchor),-1)], -1
    for s,terms in sorted(splits.items()):
        yield from equality([(("orbit",s),1),*terms])
    for a in range(3,15):
        for u in extension.union_sizes(16,a,4):
            w = rank.W(a,4,u)
            yield from equality([(w,1),*partners[a,u]])
            yield [(w,2 if a==4 else 1),(rank.k(a,4,u),-1)], int(a==u==4)
    for s,t in sorted(arcs):
        terms = [(("refined",s),sizes[t])]
        if t in active:
            terms.append((("refined",t),-sizes[s]))
        yield terms,0
    for size,copies,inside,start,_ in group.groups:
        ctr = sum(1<<(start+size*i) for i in range(copies))
        inside_leaves = ctr*((1<<inside)-1)*2
        outside_leaves = ctr*((1<<(size-1-inside))-1)*(1<<(inside+1))
        for axis,cap in [(ctr,center_cap),(inside_leaves,center_cap-4),(outside_leaves,center_cap-4)]:
            if axis:
                yield [(("refined",s),(s&axis).bit_count()) for s in active],axis.bit_count()*cap


def export(path, order, lo, hi, anchor=None, absent=(), *, members=149):
    parts = ORDERS[order]
    marks = marked_masks(parts)
    if min(s.bit_count() for s in marks) <= 7:
        raise ValueError("Local outputs at ranks 4 through 7 must be residual.")
    if anchor is not None and anchor not in placements(parts):
        raise ValueError("Ineligible four-set placement.")
    if anchor in absent or not set(absent) <= placements(parts).keys():
        raise ValueError("Inconsistent excluded orbits")
    def rows():
        for s in sorted(absent):
            yield [(("orbit",s),1)],0
        tagged = {rank.W(a,4,u) for a in range(3,15) for u in extension.union_sizes(16,a,4)} if anchor is not None else set()
        for terms,rhs in base_rows(parts,lo,hi,members=members):
            yield [(v,c) for v,c in terms if v not in tagged],rhs
        if anchor is not None:
            yield from refined_rows(parts,anchor,members=members)
    return write_conic_model(path,16,members,rows(),mark_masks=marks+([] if anchor is None else [anchor]),scalar_psd=True)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("order", type=int, choices=range(len(ORDERS)))
    parser.add_argument("low", type=int)
    parser.add_argument("high", type=int)
    parser.add_argument("--anchor", type=int)
    parser.add_argument("--absent", nargs="+", type=int, default=())
    parser.add_argument("--members", type=int, choices=(143,145,147,149), default=149)
    args = parser.parse_args()
    print(export(args.path, args.order, args.low, args.high, args.anchor, args.absent, members=args.members))
