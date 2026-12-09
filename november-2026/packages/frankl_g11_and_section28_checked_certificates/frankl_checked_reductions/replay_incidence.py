#!/usr/bin/env python3
"""Standalone integer replay of a frequency-free incidence model."""
import argparse,json
from pathlib import Path
def replay(out):
 p=json.loads((out/'parameters.json').read_text());mapping=json.loads((out/'mapping.json').read_text());vals={int(x) for x in (out/'model.txt').read_text().split() if x not in ['v','0']};g=p['g'];n=p['n']
 ts=[int(T) for T,x in mapping['types'].items() if x in vals];assert len(ts)==n and max(T.bit_count() for T in ts)<=3
 for T in ts:
  lower=0
  for R in ts:
   if R!=T and R&T==R:lower|=R
  assert lower!=T
 gs=[sum(1<<j for j,T in enumerate(ts) if T>>i&1) for i in range(g)]
 assert len(set(gs))==g and min(G.bit_count() for G in gs)>=p['minimum_generator_size']
 F={0}
 for G in gs:F.update(A|G for A in tuple(F))
 actual=[]
 for A in F-{0}:
  lower=0
  for B in F:
   if B!=A and B&A==B:lower|=B
  if lower!=A:actual.append(A)
 assert set(actual)==set(gs)
 D={0}
 for T in ts:D.update(U|T for U in tuple(D))
 assert len(D)==len(F)<=p['union_count_atmost']
 assert D=={int(U) for U,y in mapping['members'].items() if y in vals}
 assert all(A|B in F for A in F for B in F)
 if p.get('anchor_triple'):assert 7 in ts
 if p.get('small_type_catalog_case'):
  case=p['small_type_catalog_case'];assert {T for T in ts if T.bit_count()<=2}==set(case['pairs']+case['singletons'])
 if p.get('exact_maximal_types'):
  maximal=[T for T in ts if not any(T!=R and T&R==T for R in ts)]
  assert len(maximal)==p['exact_maximal_types']
  assert {T for T in maximal if T.bit_count()==2}==set(p['maximal_pairs'])
 if p.get('zero_block_product_bound'):
  z=p['zero_block_product_bound']['index_mask'];internal={U for U in D if U&z==U}
  assert len(internal)*p['zero_block_product_bound']['projection_members']<=len(F)
 for group in p.get('generator_size_order_groups') or []:assert [gs[i].bit_count() for i in group]==sorted(gs[i].bit_count() for i in group)
 if 'two_generator_union_count_atmost' in p:assert len({0,*gs,*[A|B for A in gs for B in gs]})<=p['two_generator_union_count_atmost']
 freq=[sum(A>>i&1 for A in F) for i in range(n)]
 result={'verified':True,'types':ts,'generators':gs,'family':sorted(F),'frequencies':freq,'members':len(F),'all_ordered_unions_checked':len(F)**2,'genuine_counterexample':2*max(freq)<len(F),'scope':'Incidence-only necessary model; frequency constraints absent.'}
 (out/'independent_family_replay.json').write_text(json.dumps(result,indent=2)+'\n');return result
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('out',type=Path);a=ap.parse_args();print(json.dumps(replay(a.out),indent=2))
