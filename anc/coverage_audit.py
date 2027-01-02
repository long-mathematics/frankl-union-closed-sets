"""Independent coverage check of the component templates.
Uses the edge lists only. The primary and transform checkers test arithmetic.
"""
from itertools import combinations, permutations, product, combinations_with_replacement
from pathlib import Path
from collections import Counter
import json
if not __debug__:raise RuntimeError("assertions required")
def rows(name):
    return [tuple(H) for H,m in json.loads((Path(__file__).parent/'component'/(name+'.json')).read_text())]
def digits(x):
    return [i for i in range(x.bit_length()) if x>>i&1]
def mask(T):return sum(1<<i for i in T)
D=(7,11,52,224)
# Canonical multiset of Venn region sizes, under permutations of edge names.
def venn(H):
    regions=Counter(tuple((x>>i)&1 for x in H) for i in range(max(H).bit_length()) if any(x>>i&1 for x in H))
    return min(tuple(sorted((tuple(r[i] for i in pi),n) for r,n in regions.items()))
               for pi in permutations(range(len(H))))
def connected():
    P=(7,28,112,448)
    allowed=[P[:i] for i in range(1,5)]+[D[:i] for i in range(2,5)]
    keys={venn(h) for h in allowed}
    needed={venn(h+(e,)) for h in allowed
            for e in map(mask,combinations(range(max(h).bit_length()+2),3)) if e not in h}
    forbidden=set(map(venn,rows("connected")))
    assert needed-keys==forbidden
    print("connected departures",len(forbidden))
def coords(sizes):
    start=0
    for j in sizes:
        yield start,j
        start+=2*j
def base(sizes):
    return tuple(x<<s for s,j in coords(sizes) for x in D[:j])
def parts(sizes,Z):
    return [(j,)+tuple(x>>s&((1<<(2*j))-1) for x in Z) for s,j in coords(sizes)]
def decode(row,count):
    # Recover components solely by the initial triple list.
    H=row[:-count];Z=row[-count:];sizes=[];s=0
    while H:
        j=max(j for j in (2,3,4) if H[:j]==tuple(x<<s for x in D[:j]))
        sizes.append(j);s+=2*j;H=H[j:]
    assert all(x<1<<s for x in Z)
    return tuple(sizes),parts(sizes,Z)
def swaps(j):
    for a,b in product(range(2),repeat=2):
        yield tuple(i^(a if i<2 else b if i>=2*j-2 else 0) for i in range(2*j))
def permute(x,p):return mask(p[i] for i in digits(x))
def canon(j,*xs):return (j,)+min(tuple(permute(x,p) for x in xs) for p in swaps(j))
def key(r):return tuple(sorted(canon(*t) for t in r))
def singles(rank,name):
    # Enumerate every labeled extra edge on each possible component list,
    # then quotient by the explicit twin group.
    found=set();n=0
    for r in range(1,rank+1):
        for sizes in combinations_with_replacement((2,3,4),r):
            H=base(sizes)
            for t in combinations(range(2*sum(sizes)),rank):
                x=mask(t)
                if any(x&e==e for e in H):continue
                pieces=parts(sizes,[x])
                if all(m for j,m in pieces):found.add(key(pieces));n+=1
    cert={key(decode(row,1)[1]) for row in rows(name)}
    assert cert<=found and len(cert)==len(rows(name))
    print(name,'labeled',n,'orbits',len(found),'excluded',len(cert))
    return found-cert
def directions():
    T=set(rows('directions'))
    for j in (2,3,4):
        U={mask(t) for t in combinations(range(2*j),4) if any(mask(t)&x==x for x in D[:j])}
        # All core-containing fours, including 15. Excluding u+1 of
        # these only requires an identified forbidden subconfiguration.
        limit={2:1,3:2,4:1}[j]
        banned=[set(h[j:]) for h in T if h[:j]==D[:j] and set(h[j:])<=U]
        assert all(any(b<=set(c) for b in banned) for c in combinations(U,limit+1))
    # Compute all maximal compatible opposite neighborhoods by
    # intersection. A mixed set of size N-1 must contain both directions.
    for i,j in combinations_with_replacement((2,3,4),2):
        H=base((i,j));N=2*i*j
        L=[a|1<<k for k in range(2*i,2*i+2*j) for a in H[:i]]
        R=[a|1<<k for k in range(2*i) for a in H[i:]]
        records={frozenset(h[len(H):]) for h in T if h[:len(H)]==H and set(h[len(H):])<=set(L+R)}
        avail={x:frozenset(y for y in R if frozenset([x,y]) not in records) for x in L}
        # Work from right to left, traversing only neighborhoods with a
        # common left neighbor. Stop at N-2. Check by unordered edge sets.
        states=[((),set(L))];n=0
        for y in R:
            states+= [(z+(y,),good) for z,possible in states if len(z)<N-2
                       if (good:={x for x in possible if y in avail[x]})]
        for z,possible in states[1:]:
            for w in combinations(possible,N-1-len(z)):
                assert frozenset(z+w) in records
                n+=1
        print("directions",i,j,"mixed after pair exclusions",n)
def crossings(res):
    # Separate certificates that add arrows to one crossing from those
    # that prohibit two core-free crossings.
    forbidden=set();arrows=set()
    for h in rows("overlap"):
        H=tuple(e for e in h if e.bit_count()==3)
        Z=tuple(e for e in h if e.bit_count()==4)
        assert h==H+Z
        sizes,pieces=decode(h,len(Z))
        if any(e&a==a for e in Z for a in H):
            assert not any(Z[0]&a==a for a in H)
            arrows.add(h)
        else:
            assert len(Z)==2
            forbidden.add(key(pieces))
    for p in res:
        assert len(p)>1
        sizes=tuple(j for j,x in p)
        # The orientation certificate may store components in another order.
        p=sorted(p,key=lambda a:(a[1].bit_count(),a))
        sizes=tuple(j for j,x in p)
        off=list(coords(sizes));z=sum(x<<s for (s,j),(_,x) in zip(off,p))
        for i,h in permutations(range(len(p)),2):
            for cores in ([(7,),(11,)] if len(p)==2 else [(7,11)]):
                assert any(base(sizes)+(z,)+tuple((t<<off[i][0])|(1<<(v+off[h][0])) for t in cores) in arrows
                           for v in digits(p[h][1]))
    # Place the second set one component at a time, either new or on
    # any unused matching first component, in all local orientations.
    def overlay(a,b):
        if not b:
            if sum(x*y>0 for j,x,y in a)>=2 and any(x!=y for j,x,y in a):yield key(a)
            return
        j,y=b[0]
        yield from overlay(a+[(j,0,y)],b[1:])
        for i,(k,x,used) in enumerate(a):
            if k!=j or used:continue
            for u in {permute(y,p) for p in swaps(j)}:
                yield from overlay(a[:i]+[(k,x,u)]+a[i+1:],b[1:])
    needed={r for p,q in product(res,repeat=2) for r in overlay([(j,x,0) for j,x in p],q)}
    assert needed==forbidden
    print("arrows",len(arrows),"two-crossing orbits",len(needed))
if __name__=='__main__':
    connected()
    assert not singles(3,"allocations")
    directions()
    res=singles(4,"light")
    assert len(res)==11
    crossings(res)
    print("PASS")
