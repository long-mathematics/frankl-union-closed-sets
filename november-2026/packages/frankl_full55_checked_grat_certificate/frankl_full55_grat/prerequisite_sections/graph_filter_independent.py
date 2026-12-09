#!/usr/bin/env python3
"""Independent census via vertex coverage inside each subset (not closure iteration)."""
import itertools,json,time
from pathlib import Path
start=time.monotonic();pairs=list(itertools.combinations(range(6),2));edge_masks=[(1<<i)|(1<<j) for i,j in pairs]
inside={(U,i):sum(1<<e for e,(a,b) in enumerate(pairs) if i in [a,b] and edge_masks[e]&U==edge_masks[e]) for U in range(64) for i in range(6) if U&(1<<i)}
counts={m:{'families':0,'minimum_filter_histogram':{},'qualifying':0} for m in [28,29,30]};total=0
for S in range(64):
 allowed=[e for e,E in enumerate(edge_masks) if E&S!=E]
 subsets=[0]
 for e in allowed:subsets += [x|(1<<e) for x in subsets]
 requirements=[tuple(inside[U,i] for i in range(6) if U&(1<<i) and not S&(1<<i)) for U in range(64)]
 for graph in subsets:
  total+=1
  if any(not graph&r for r in requirements[63]):continue
  members=[U for U,rs in enumerate(requirements) if all(graph&r for r in rs)]
  if len(members) not in counts:continue
  H=[1<<i for i in range(6) if S&(1<<i)]+[T for e,T in enumerate(edge_masks) if graph&(1<<e)]
  best=min(sum(U&T==T for U in members) for T in H)
  record=counts[len(members)];record['families']+=1;record['minimum_filter_histogram'][best]=record['minimum_filter_histogram'].get(best,0)+1
  if best>=len(members)-15:record['qualifying']+=1
result={'unique_irreducible_presentations':total,'support_six_results':counts,'seconds':time.monotonic()-start,'method':'Every selected vertex must be a singleton or have an edge inside the subset.'}
assert total==564929
assert [counts[m]['families'] for m in [28,29,30]]==[8190,5820,9870]
assert all(v['qualifying']==0 for v in counts.values())
Path(__file__).with_name('graph_filter_independent_result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
