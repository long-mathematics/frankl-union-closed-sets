#!/usr/bin/env python3
"""Complete singleton/pair orbit catalog for g11, using b+2c<=6.

Connected components with at most6edges have at most7vertices. Canonical
labeling exhausts every degree-and-color preserving permutation; component
multisets then give every graph, with unused unmarked vertices appended.
"""
import collections,hashlib,itertools,json,time
from pathlib import Path
H=Path(__file__).resolve().parent
def canon(n,edges,marks=0):
 degrees=[sum(v in e for e in edges) for v in range(n)];groups=collections.defaultdict(list)
 for v in range(n):groups[bool(marks&(1<<v)),degrees[v]].append(v)
 groups=[groups[k] for k in sorted(groups)];lookup={tuple(sorted(e)) for e in edges};best=None
 for blocks in itertools.product(*(itertools.permutations(group) for group in groups)):
  order=sum((tuple(x) for x in blocks),());mark=sum(1<<i for i,v in enumerate(order) if marks&(1<<v))
  code=sum(1<<j for j,(u,v) in enumerate(itertools.combinations(range(n),2)) if tuple(sorted((order[u],order[v]))) in lookup)
  key=(n,mark,code)
  if best is None or key<best:best=key
 return best
def decode(key):
 n,mark,code=key;edges=[e for i,e in enumerate(itertools.combinations(range(n),2)) if code&(1<<i)];return n,edges,mark
uncolored=set();labeled_counts={};start=time.monotonic()
for n in range(2,8):
 all_edges=list(itertools.combinations(range(n),2))
 for e in range(n-1,min(6,len(all_edges))+1):
  count=0
  for edges in itertools.combinations(all_edges,e):
   reached={0}
   while True:
    expanded=reached|{v for edge in edges if any(x in reached for x in edge) for v in edge}
    if expanded==reached:break
    reached=expanded
   if len(reached)!=n:continue
   count+=1;uncolored.add(canon(n,edges))
  labeled_counts[f'{n},{e}']=count
colored={(1,1,0)}
for key in sorted(uncolored):
 n,edges,_=decode(key);e=len(edges)
 for mark in range(1<<n):
  if e+2*mark.bit_count()>6:continue
  if any(mark&(1<<u) and mark&(1<<v) for u,v in edges):continue
  colored.add(canon(n,edges,mark))
components=sorted(colored);cases=[]
def visit(chosen,start_index,cost,vertices):
 edges=[];singles=[];offset=0
 for index in chosen:
  n,es,mark=decode(components[index]);edges.extend((1<<(u+offset))|(1<<(v+offset)) for u,v in es);singles.extend(1<<(i+offset) for i in range(n) if mark&(1<<i));offset+=n
 b=len(edges);c=len(singles);small=edges+singles;degrees=[sum(bool(T&(1<<i)) for T in small) for i in range(11)];surplus=6-b-2*c
 impossible=sum(max(0,d-3) for d in degrees)>surplus
 cases.append({'case_id':len(cases),'component_indices':chosen,'pairs':edges,'singletons':singles,'b':b,'c':c,'triples':13-b-c,'surplus':surplus,'used_vertices':vertices,'small_degrees':degrees,'immediate_degree_impossible':impossible})
 for index in range(start_index,len(components)):
  n,es,mark=decode(components[index]);dc=len(es)+2*mark.bit_count()
  if cost+dc<=6 and vertices+n<=11:visit(chosen+[index],index,cost+dc,vertices+n)
visit([],0,0,0)
result={'generator_indices':11,'small_type_budget':'b+2c<=6','canonicalization':'All degree-and-singleton-color preserving permutations in each connected component; ordered multisets of components.','unmarked_isolated_vertices':'Appended until there are eleven indices.','component_count':len(components),'case_count':len(cases),'components':[{'key':key,'n':decode(key)[0],'edges':decode(key)[1],'singleton_mask':decode(key)[2]} for key in components],'connected_labeled_counts':labeled_counts,'cases':cases,'seconds':time.monotonic()-start,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(H/'small_type_catalog.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['components','cases','connected_labeled_counts']},indent=2))
