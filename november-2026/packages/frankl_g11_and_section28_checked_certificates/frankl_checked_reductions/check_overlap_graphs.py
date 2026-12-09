#!/usr/bin/env python3
"""Two independent finite checks of the graph calculation in Reduction2."""
import hashlib,itertools,json
from pathlib import Path
H=Path(__file__).resolve().parent;records=[]
for t,d in [(4,4),(4,5),(4,6),(5,7)]:
 for edges in itertools.combinations(list(itertools.combinations(range(t),2)),d):
  stars=[sum(1<<j for j,e in enumerate(edges) if v in e) for v in range(t)]
  if t==5 and max(s.bit_count() for s in stars)>3:continue
  closure={0}
  for star in stars:closure|={A|star for A in tuple(closure)}
  # Independent route: uncovered edges are exactly edges induced on the
  # complement of the chosen vertex set. Enumerate those induced subgraphs.
  induced={sum(1<<j for j,(u,v) in enumerate(edges) if mask&(1<<u) and mask&(1<<v)) for mask in range(1<<t)}
  assert closure=={((1<<d)-1)^x for x in induced}
  bound={(4,4):9,(4,5):11,(4,6):12,(5,7):11}[t,d];assert len(closure)>=bound
  records.append({'vertices':t,'edges':edges,'star_closure':sorted(closure),'size':len(closure),'lower_bound':bound})
result={'all_graphs_checked':True,'independent_methods_agree':True,'number_of_graphs':len(records),'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'records':records}
(H/'overlap_graph_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='records'}))
