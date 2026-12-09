#!/usr/bin/env python3
"""Independent standard-library SAT-family replay for both section encodings."""
import argparse,hashlib,json
from pathlib import Path

def closure(generators):
 F={0}
 for G in generators:F|={A|G for A in tuple(F)}
 return F

def replay(model,run):
 assert hashlib.sha256((model/'instance.cnf').read_bytes()).digest()==hashlib.sha256((run/'instance.cnf').read_bytes()).digest()
 vals={int(v) for v in (run/'model.txt').read_text().split() if v not in ['v','0']};assert not any(-v in vals for v in vals)
 clauses=0;cl=[]
 for line in (run/'instance.cnf').read_text().splitlines():
  if line.startswith(('c','p')):continue
  for v in map(int,line.split()):
   if v:cl.append(v)
   else:assert any(x in vals for x in cl);cl=[];clauses+=1
 assert not cl
 mapping=json.loads((model/'mapping.json').read_text())
 if 'rows' in mapping:
  p=json.loads((model/'parameters.json').read_text());n=p['n_max'];m=p['members'];cap=p['frequency_cap']
  rows=[sum(1<<i for i,x in enumerate(row) if (x if isinstance(x,bool) else x in vals)) for row in mapping['rows']]
  assert rows==sorted(rows) and len(rows)==len(set(rows))==m;F=set(rows)
  assert min(A.bit_count() for A in F if A)>=p['minimum_nonempty_size']
 else:
  p=json.loads((model/'scope.json').read_text());g=p['indices'];m=p['members'];cap=m-p['minimum_filter']
  H=sorted(int(T) for T,v in mapping['types'].items() if v in vals);assert all(0<T<1<<g and T.bit_count()<=p['type_size_atmost'] for T in H)
  assert not p.get('selected_atmost') or len(H)<=p['selected_atmost'];D=closure(H)
  assert D=={int(U) for U,v in mapping['members'].items() if v in vals} and len(D)==m and (1<<g)-1 in D
  n=len(H);generators=[sum(1<<j for j,T in enumerate(H) if T&(1<<i)) for i in range(g)]
  F=closure(generators);assert F=={sum(1<<j for j,T in enumerate(H) if T&U!=T) for U in D}
  assert all(sum(T&U==T for U in D)>=p['minimum_filter'] for T in H)
 assert len(F)==m and 0 in F and all(A|B in F for A in F for B in F)
 freq=[sum(bool(A&(1<<i)) for A in F) for i in range(n)];assert max(freq)<=cap
 irreducible=[]
 for A in F-{0}:
  below=0
  for B in F:
   if B!=A and B&A==B:below|=B
  if below!=A:irreducible.append(A)
 if p.get('frequency_order'):assert freq==sorted(freq)
 if p.get('maximum_frequency_equals_cap'):assert max(freq)==cap
 if p.get('minimum_actual_irreducibles'):assert len(irreducible)>=p['minimum_actual_irreducibles']
 if p.get('irreducible_omits_abundant_point'):assert all(any(f==cap and not A&(1<<i) for i,f in enumerate(freq)) for A in irreducible)
 if p.get('minimum_active_support'):assert sum(f>0 for f in freq)>=p['minimum_active_support']
 if p.get('three_irreducible_deletion_cut'):
  import itertools
  for deleted in itertools.combinations(irreducible,3):
   remaining=F-set(deleted)
   assert max(sum(bool(A&(1<<i)) for A in remaining) for i in range(n))>=(len(remaining)+1)//2
 if p.get('exact_generators'):assert len(set(generators))==g and set(generators)==set(irreducible)
 result={'verified':True,'actual_family':sorted(F),'frequencies':freq,'actual_irreducibles':sorted(irreducible),'all_ordered_unions_checked':m*m,
         'CNF_clauses_checked':clauses,'all_coordinates_strictly_rare':2*max(freq)<m,'scope':'Section family; no extension to a55-member candidate is asserted.'}
 (run/'independent_replay_saved.json').write_text(json.dumps(result,indent=2)+'\n');return result
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--model',type=Path,required=True);ap.add_argument('--run',type=Path,required=True);a=ap.parse_args();r=replay(a.model,a.run);print(json.dumps({k:v for k,v in r.items() if k not in ['actual_family','actual_irreducibles']},indent=2))
