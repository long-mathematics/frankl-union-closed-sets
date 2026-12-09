#!/usr/bin/env python3
"""Independent set-union enumeration for the eight-point counting argument."""
import collections,itertools,json
from pathlib import Path
Q=[A for A in range(256) if A.bit_count()==4]
fibres=0
for A in Q:
    hist=collections.Counter(A|B for B in Q)
    assert hist[A]==1 and hist[255]==1
    for C,count in hist.items():
        if C in (A,255):continue
        j=C.bit_count()-4
        assert count==[0,4,6,4][j] and count<=4*j
    fibres+=len(Q)
checks=0
for g in [1,2,3]:
    for G in itertools.combinations(Q,g):
        F={0}
        for A in G:F|={B|A for B in tuple(F)}
        assert all(A|B in F for A in F for B in F)
        assert all(A==0 or A.bit_count()>=4 for A in F)
        d=[sum(A>>v&1 for A in F) for v in range(8)]
        assert 21*len(F)<=40*max(d)+4
        checks+=1
attainer=[0,15,240,255]
assert all(A|B in attainer for A in attainer for B in attainer)
assert 21*len(attainer)==40*max(sum(A>>v&1 for A in attainer) for v in range(8))+4
result={'all_union_fibres_checked':True,'ordered_quadruple_pairs':fibres,
 'generated_family_presentations_checked':checks,'all_unions_and_frequencies_replayed':True,
 'equality_attainer':attainer,'attainer_M':4,'attainer_D':2,
 'scope':'The written counting proof is general; generated-family checks are sanity tests, not exhaustive coverage of all families.'}
Path(__file__).with_name('eight_point_bound_replay.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
