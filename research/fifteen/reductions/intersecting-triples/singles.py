"""Integer check for two intersecting triples. No solver dependencies."""
from itertools import permutations
from collections import Counter
if not __debug__: raise RuntimeError('enable assertions')

def fibres(n,edges):
    # Every nonempty trace contains the whole support, by adjoining both triples.
    top=(1<<n)-1
    forcing=[{s,s|edges[0],s|edges[1],top} for s in range(1<<n)]
    def visit(included,excluded):
        undecided=set(range(top+1))-included-excluded
        if not undecided:
            yield included
            return
        s=max(undecided)
        yield from visit(included,excluded|{s})
        more=included|forcing[s]|{s|k for k in included}
        if not more&excluded:
            yield from visit(more,excluded)
    yield from visit({top},set())

def verify(n,edges,certs):
    # Cover every allowed set of at most three singleton traces up to symmetry.
    masks=set()
    for perm in permutations(range(n)):
        def move(s):
            return sum(1<<j for i,j in enumerate(perm) if s>>i&1)
        if set(map(move,edges))==set(edges):
            for T,w in certs:
                assert len(w)==n and min(w)>0
                masks.add(move(T))
    for s in range(1<<n):
        if s.bit_count()<=3:
            assert any(s|t==t for t in masks)
    coeff=[[(2*sum(w[i] for i in range(n) if s>>i&1)-sum(w))
            for s in range(1<<n)] for T,w in certs]
    counts=Counter()
    total=0
    for H in fibres(n,edges):
        total+=1
        pure=sum(1<<i for i in range(n) if 1<<i in H) if 0 in H else 0
        for (T,w),row in zip(certs,coeff):
            if pure|T==T:
                slack=sum(row[s] for s in H)
                assert slack>=0,(n,T,w,H,slack)
                counts[T]+=1
    print('Support',n,'stable nonempty fibres',total,'mask counts',sorted(counts.items()))
if __name__=='__main__':
    verify(4,(7,11),[(7,(32,32,27,9)),(13,(1,1,1,1))])
    verify(5,(7,28),[(7,(4,4,8,5,3)),(11,(20,20,28,20,13)),(13,(9,7,16,11,5))])
