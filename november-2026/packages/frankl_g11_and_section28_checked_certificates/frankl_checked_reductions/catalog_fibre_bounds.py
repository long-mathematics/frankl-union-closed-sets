#!/usr/bin/env python3
"""Certified finite evaluation of the general surplus/fibre invariant."""
import itertools,json,time
from pathlib import Path
H=Path(__file__).resolve().parent
def closure(gs):
 F={0}
 for G in gs:F|={A|G for A in tuple(F)}
 return F
catalog=json.loads((H/'small_type_catalog.json').read_text());results=[];start=time.monotonic()
for case in catalog['cases']:
 small=case['pairs']+case['singletons'];stars=[sum(1<<j for j,T in enumerate(small) if T&(1<<i)) for i in range(11)];F=closure(stars);N=len(F);zero=[i for i,G in enumerate(stars) if G==0]
 result={'case_id':case['case_id'],'projection_members':N,'zero_projection_generators':zero,'lower_bound':N,'exclusion':None}
 if case['immediate_degree_impossible']:result['exclusion']='small_type_incidence_exceeds_total_surplus'
 elif N>55:result['exclusion']='projection_has_more_than55members'
 elif zero and 2*N+len(zero)-1>55:
  u=zero[0];possible=[(1<<u)|(1<<a)|(1<<b) for a,b in itertools.combinations([i for i in range(11) if i!=u],2)];mask=sum(1<<p for p in F);unavoidable=[]
  for T in possible:
   without=closure([G for i,G in enumerate(stars) if not T&(1<<i)]);assert without<=F
   unavoidable.append(mask^sum(1<<p for p in without))
  best=-1;best_types=None;allowed=0
  for indices in itertools.combinations(range(len(possible)),3):
   chosen=[possible[i] for i in indices]
   extra=sum(max(0,case['small_degrees'][v]+sum(bool(T&(1<<v)) for T in chosen)-3) for v in range(11))
   if extra>case['surplus']:continue
   allowed+=1;bad=unavoidable[indices[0]]&unavoidable[indices[1]]&unavoidable[indices[2]];size=bad.bit_count()
   if size>best:best=size;best_types=chosen
  result.update(fibre_generator=u,admissible_three_type_choices=allowed,maximum_unavoidable_patterns=best,worst_types=best_types)
  if not allowed:result['exclusion']='no_three_point_types_fit_incidence_surplus'
  else:
   result['lower_bound']=2*N-best+len(zero)-1
   if result['lower_bound']>55:result['exclusion']='surplus_and_fibre_bound_exceeds55'
 results.append(result)
report={'cases':results,'case_count':len(results),'excluded_by_invariants':sum(x['exclusion'] is not None for x in results),'remaining_cases':sum(x['exclusion'] is None for x in results),'seconds':time.monotonic()-start,'interpretation':'Necessary g11 incidence invariants, independent of rarity. A remaining case is unresolved, not feasible.'}
(H/'catalog_fibre_bounds.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='cases'},indent=2))
