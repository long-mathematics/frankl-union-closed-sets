#!/usr/bin/env python3
"""Independent meet-in-the-middle replay; no SAT or producer imports."""
import collections,itertools,json,time
from pathlib import Path
H=Path(__file__).resolve().parent;start=time.monotonic()
records=json.loads((H/'endpoint_prefixes.json').read_text())['orbits']
produced=json.loads((H/'endpoint_enumeration.json').read_text())
pairs=[3,12,48,192];target=(1,2,2,2,2,2,2,2,3,3,3)
raw=set()
for a in range(2,11):
 for b,c,d in itertools.product(range(1,11),repeat=3):
  if b in [2,3] or c in [4,5] or d in [6,7]:continue
  ts=tuple(sorted([3|(1<<a),12|(1<<b),48|(1<<c),192|(1<<d)]))
  if all(sum(T>>i&1 for T in ts)<=target[i] for i in range(11)):raw.add(ts)
covered=set()
for row in records:
 orbit=set()
 for blocks in itertools.permutations([(2,3),(4,5),(6,7)]):
  for flips in itertools.product([False,True],repeat=3):
   for zeros in itertools.permutations([8,9,10]):
    perm=[0,1]+[v for B,f in zip(blocks,flips) for v in (B[::-1] if f else B)]+list(zeros)
    orbit.add(tuple(sorted(sum(1<<perm[i] for i in range(11) if T>>i&1) for T in row['triples'])))
 assert orbit<=raw and len(orbit)==row['labelled_prefixes'] and not (orbit&covered)
 covered|=orbit
assert covered==raw
hist=collections.Counter();counts=[];total_actual=0;total_complete=0
for index,row in enumerate(records):
 prefix=row['triples'];deficit=tuple(target[i]-sum(T>>i&1 for T in prefix) for i in range(11))
 available=[sum(1<<i for i in C) for C in itertools.combinations([i for i,d in enumerate(deficit) if d],3)]
 available=[T for T in available if all(T&P!=P for P in pairs)]
 edgepairs=collections.defaultdict(list)
 for A,B in itertools.combinations(available,2):
  ds=tuple((A>>i&1)+(B>>i&1) for i in range(11))
  if all(d<=r for d,r in zip(ds,deficit)):edgepairs[ds].append(tuple(sorted((A,B))))
 complete=actual=0
 for ds,lefts in edgepairs.items():
  complement=tuple(r-d for r,d in zip(deficit,ds))
  for A,B in lefts:
   for C,D in edgepairs.get(complement,[]):
    if B>=C:continue
    complete+=1
    types=[1,*pairs,*prefix,A,B,C,D]
    gs=[sum(1<<j for j,T in enumerate(types) if T>>i&1) for i in range(11)]
    if len(set(gs))!=11:continue
    assert all(G.bit_count()==3 for G in gs)
    # Equal-sized, distinct generators are automatically actual irreducibles.
    actual+=1
    dual={0}
    for T in types:dual.update(U|T for U in tuple(dual))
    hist[len(dual)]+=1
 complete_record={'id':index,'completions':complete,'actual':actual}
 assert complete_record==produced['prefix_orbits'][index],(complete_record,produced['prefix_orbits'][index])
 counts.append(complete_record);total_actual+=actual;total_complete+=complete
assert dict(sorted(hist.items()))=={int(k):v for k,v in produced['histogram'].items()}
w=produced['witness_types'];gs=[sum(1<<j for j,T in enumerate(w) if T>>i&1) for i in range(11)];F={0}
for G in gs:F.update(A|G for A in tuple(F))
assert len(F)==min(hist)==produced['minimum_members']
assert all(A|B in F for A in F for B in F)
replay={'all_checks_passed':True,'all_labelled_prefixes_covered':len(raw),'disjoint_prefix_orbits':len(records),'completion_algorithm':'Independent two-edge meet-in-the-middle, all four-edge sets counted exactly once.','closure_algorithm':'Union closure of point types, unlike producer original-generator closure.','completions':total_complete,'actual':total_actual,'minimum_members':min(hist),'witness_family':sorted(F),'witness_frequencies':[sum(A>>i&1 for A in F) for i in range(13)],'all_ordered_witness_unions_checked':len(F)**2,'seconds':time.monotonic()-start}
(H/'endpoint_enumeration_independent_replay.json').write_text(json.dumps(replay,indent=2)+'\n')
print(json.dumps({k:v for k,v in replay.items() if k not in ['witness_family','witness_frequencies']}))
