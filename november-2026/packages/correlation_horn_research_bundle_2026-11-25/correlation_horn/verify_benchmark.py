#!/usr/bin/env python3
"""Recheck the saved benchmark using direct sets and its Horn truth table."""
import itertools,json
from collections import Counter
from pathlib import Path
from verify import stats
H=Path(__file__).resolve().parent
b=json.loads((H/'benchmark_verified.json').read_text());F=b['family'];n=b['n'];rules=b['rules']
C=[a for a in range(1<<n) if all((a&p)!=p or a>>h&1 for p,h in rules)]
assert sorted(((1<<n)-1)^a for a in C)==F
s=stats(F,n)
assert s==b['statistics'] and s['union_closed'] and not s['one_step_failures']
for mask in range(1,1<<n):
    if not mask&1 or mask==(1<<n)-1:continue
    P={a&mask for a in F};Q={a&(((1<<n)-1)^mask) for a in F}
    assert len(P)*len(Q)>len(F)
blocks=[[a for a in F if a&3==bits] for bits in range(4)]
assert list(map(len,blocks))==b['pair_block_sizes']
fibres=Counter(a|c for a in blocks[1] for c in blocks[2])
assert set(fibres)<=set(blocks[3])
assert max(fibres.values())==b['largest_cross_union_fibre']
assert {str(k):v for k,v in sorted(Counter(fibres.values()).items())}==b['cross_union_fibre_histogram']
for c in F:
    I=[a for a in F if a&c==a]
    if len(F)<2*len(I)<2*len(F):
        assert any(2*s['degrees'][y]>=len(F) and 2*sum(a>>y&1 for a in I)>=len(I) for y in range(n))
print(json.dumps({'passed':True,'n':n,'M':len(F),'maximum_degree':max(s['degrees']),
 'pair_block_sizes':list(map(len,blocks)),'all_coordinate_bipartitions_checked':True}))
