#!/usr/bin/env python3
"""Independent exhaustive replay, using all2048 generator subsets."""
import itertools,json,time
from pathlib import Path
H=Path(__file__).resolve().parent;catalog=json.loads((H/'small_type_catalog.json').read_text());bounds=json.loads((H/'catalog_fibre_bounds.json').read_text());start=time.monotonic();checked=[]
for case,record in zip(catalog['cases'],bounds['cases']):
 assert case['case_id']==record['case_id'];small=case['pairs']+case['singletons'];degree=[sum(bool(T&(1<<i)) for T in small) for i in range(11)]
 assert degree==case['small_degrees'] and case['surplus']==6-len(case['pairs'])-2*len(case['singletons'])
 image=[sum(1<<j for j,T in enumerate(small) if T&S) for S in range(2048)];patterns=set(image);assert len(patterns)==record['projection_members']
 zero=[i for i in range(11) if not image[1<<i]];assert zero==record['zero_projection_generators']
 if 'fibre_generator' in record:
  u=record['fibre_generator'];triples=[T for T in range(2048) if T&(1<<u) and T.bit_count()==3];badsets={T:patterns-{image[S] for S in range(2048) if not S&T} for T in triples};best=-1;admissible=0
  for three in itertools.combinations(triples,3):
   loads=[degree[i]+sum(bool(T&(1<<i)) for T in three) for i in range(11)]
   if sum(max(3,x) for x in loads)>33+case['surplus']:continue
   admissible+=1;best=max(best,len(badsets[three[0]]&badsets[three[1]]&badsets[three[2]]))
  assert admissible==record['admissible_three_type_choices'] and best==record['maximum_unavoidable_patterns']
  if admissible:assert record['lower_bound']==2*len(patterns)-best+len(zero)-1
 if record['exclusion'] in ['projection_has_more_than55members','surplus_and_fibre_bound_exceeds55']:assert record['lower_bound']>55
 if record['exclusion']=='small_type_incidence_exceeds_total_surplus':assert sum(max(3,d) for d in degree)>33+case['surplus']
 checked.append(case['case_id'])
report={'all_finite_fibre_bounds_independently_replayed':True,'case_count':len(checked),'seconds':time.monotonic()-start,'checked_cases':checked};(H/'catalog_fibre_independent_replay.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='checked_cases'}))
