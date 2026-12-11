"""The two unweighted 18-point star relaxations."""
from collections import defaultdict
from itertools import chain
from math import comb
from prefixes import FRONT, K, L, M, N, TARGET, comparable_cases, g, pair_table, rank, reserved_gain
from star_orders import profiles, center_mask
from anchor import equality


def possible(parts, row, gap):
    """Bound how many members avoiding a center can map to B-unions missing its leaf."""
    if (row & center_mask(parts)).bit_count() < 3:
        return False
    offset = 0
    for size in parts:
        inside = ((row >> offset) & ((1 << size) - 1)).bit_count()
        offset += size
        if 0 < inside < size:
            exterior = row.bit_count() - inside
            missing = size - inside
            images = (gap+1) // (1 << (missing-1))
            first = 1 + sum(comb(exterior,r) for r in range(4,exterior+1))
            if first + (images-1)*(1 << exterior) < M-74:
                return False
    return True


def envelope_rows(indices, gap):
    orders = list(g.partitions(N, N-3))
    support = defaultdict(list)
    for ix, i in enumerate(indices):
        parts = orders[i]
        marks = g.marked_masks(parts)
        marked = set(marks)
        layers = defaultdict(list)
        for row, weight in profiles(parts):
            a = row.bit_count()
            if 4 <= a <= N-2 and row not in marked and possible(parts,row,gap):
                layers[a].append((row,weight))
        for a in range(4,N-1):
            yield [(g.conditional(ix,a),1), (g.conditional(ix,0),-sum(w for _,w in layers[a]))], 0
            for b in sorted({v.bit_count() for v in marked if v.bit_count() < N}):
                partners = [v for v in marks if v.bit_count() == b]
                for u in g.extension.union_sizes(N,a,b):
                    values = [sum((row | v).bit_count() == u for v in partners) for row,_ in layers[a]]
                    if values:
                        support[a,b,u].append((ix,min(values),max(values)))
    for (a,b,u), group in support.items():
        yield [(rank.W(a,b,u),1)] + [(g.conditional(ix,a),-hi) for ix,lo,hi in group], 0
        yield [(rank.W(a,b,u),-1)] + [(g.conditional(ix,a),lo) for ix,lo,hi in group], 0


def frequency(d):
    return ("frequency",d)


def hits(a,d):
    return ("hits",a,d)


def degree_rows(low):
    yield from equality([(frequency(d),1) for d in range(low,K+1)], N)
    for d in range(low,K+1):
        yield from equality([(hits(a,d),1) for a in range(4,N-1)] + [(frequency(d),-d)])
    for a in range(4,N-1):
        yield from equality([(hits(a,d),1) for d in range(low,K+1)] + [(rank.F(a),-a)])
        yield from equality([(rank.k(a,b,u),a+b-u) for b in range(4,N-1)
                             for u in g.extension.union_sizes(N,a,b) if a+b>u]
                            + [(hits(a,d),-d) for d in range(low,K+1)])
        yield [(rank.F(a),low*(N-a))] + [(rank.k(a,b,u),a-u) for b in range(4,N-1)
                                          for u in g.extension.union_sizes(N,a,b) if u>a], 0


def moment_rows():
    cases = comparable_cases()[1]
    cmin = min(c for _,c,l in cases)
    lmin = min(l for _,c,l in cases)
    ming = min(c-l for _,c,l in cases)
    maxg = max(c-l for _,c,l in cases)
    low = min(d for d in range(2,K+1) if reserved_gain(N,M,d,d)<TARGET)
    yield from degree_rows(low)
    yield [(frequency(K),-1)], -5
    support = pair_table()
    freq = defaultdict(list)
    eqs = defaultdict(list)
    for (a,b,c) in support:
        pair = ('pairprofile',a,b,c)
        for j, value in enumerate((1,c,c*c,a+b,(a+b)*c,2*a*b,a*a+b*b)):
            eqs[j].append((pair,value))
        freq[a].append((pair,1))
        freq[b].append((pair,1))
    for d in range(low,K+1):
        yield from equality(freq[d]+[(frequency(d),-(N-1))])
    yield [(('pairprofile',a,b,c),-1) for a,b,c in support if a==b==K], -10
    for a in range(4,N-1):
        eqs[1].append((rank.F(a),-comb(a,2)))
        eqs[3].append((rank.F(a),-(N-1)*a))
        for b in range(4,N-1):
            for u in g.extension.union_sizes(N,a,b):
                p = rank.k(a,b,u)
                h = a+b-u
                for j,v in ((2,comb(h,2)),(4,(a-1)*h),(5,a*b-h),(6,(N-1)*h)):
                    eqs[j].append((p,-v))
    for j in range(7):
        yield from equality(eqs[j], comb(N,2) if j==0 else 0)

    leaves = [(rank.S(b),N-1-b) for b in range(8,N-1)]
    yield leaves + [(('pairprofile',a,b,c),-1) for a,b,c in support if c==a and ming<=b-a<=maxg], 0
    yield leaves + [(frequency(d),-1) for d in range(lmin,K-4+1)], 0
    for b in range(8,N-1):
        size = N-b
        h = [(rank.W(a,b,u),u-b-1) for a in range(4,N-1)
             for u in g.extension.union_sizes(N,a,b) if u>b]
        yield [(p,-1) for p,w in h] + [(rank.S(b),cmin)], 0
        yield [(p,-w) for p,w in h] + [(rank.S(b),lmin*(size-1))], 0
        for sign,cap in ((1,maxg),(-1,ming)):
            yield [(p,sign*(size-1-w)) for p,w in h] + [(rank.S(b),-sign*cap*(size-1))], 0


def eligible():
    admitted, packed = g.screen(N,M,0)
    orders = list(g.partitions(N,N-3))
    return sorted(i for i in set(admitted)-set(packed) if max(orders[i])>1)


def export(path, indices, high):
    baseline, cases = comparable_cases()
    gap = max(c-l for _,c,l in cases)
    base, _ = g.group_rows(N,M,0,indices,True)
    orders = list(g.partitions(N,N-3))
    marks = [(g.conditional(ix,0),g.marked_masks(orders[i])) for ix,i in enumerate(indices)]
    cells = g.weights(rank)
    extra = () if high else chain(envelope_rows(indices,gap),moment_rows())
    score = TARGET if high else baseline
    penalty = [(rank.S(N),(4.48*N*K+score)/L**2)]+[(rank.F(a),-4.48*a/L**2) for a in range(3,N-1)]
    rows = chain(base.values(),g.local_rows(),g.hull_rows(rank),
                 g.leaf_rows(rank,g.extension.caps(N,0),N,M,range(4,8)),
                 g.count_rows(indices,N,L,0,L),g.constraints(rank,g.extension,N,cells),extra)
    return g.write_conic_model(path,N,M,rows,scalar_psd=True,mark_mixture=marks,
                               resolved_outputs=cells,entropy_penalty=penalty)
