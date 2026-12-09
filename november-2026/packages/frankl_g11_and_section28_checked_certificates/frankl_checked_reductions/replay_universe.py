#!/usr/bin/env python3
"""Independent integer family verification; does not import any encoder."""
import argparse,hashlib,json
from pathlib import Path

def check(model,run):
 assert hashlib.sha256((model/'instance.cnf').read_bytes()).digest()==hashlib.sha256((run/'instance.cnf').read_bytes()).digest()
 vals={int(x) for x in (run/'model.txt').read_text().split() if x not in ['v','0']};assert not any(-x in vals for x in vals)
 p=json.loads((model/'parameters.json').read_text());mapping=json.loads((model/'mapping.json').read_text())
 F={int(A) for A,x in mapping['members'].items() if x in vals};n=p['n_exact_support'];m=p['members'];cap=p['frequency_cap']
 assert len(F)==m and 0 in F and (1<<n)-1 in F
 assert all(A|B in F for A in F for B in F)
 freq=[sum(bool(A&(1<<i)) for A in F) for i in range(n)]
 assert max(freq)==cap and min(A.bit_count() for A in F-{0})>=p['minimum_nonempty_size']
 if p['frequency_order']:
  for group in p.get('frequency_order_groups',[list(range(n))]):assert [freq[i] for i in group]==sorted(freq[i] for i in group)
 if p.get('anchor_member') is not None:assert p['anchor_member'] in F
 if p.get('minimum_layer_lower_bound'):assert sum(A.bit_count()==p['minimum_nonempty_size'] for A in F)>=p['minimum_layer_lower_bound']
 irreducibles=[]
 for A in F-{0}:
  below=0
  for B in F:
   if B!=A and B&A==B:below|=B
  if below!=A:irreducibles.append(A)
 assert len(irreducibles)>=p['minimum_actual_irreducibles']
 if p['irreducible_omits_abundant_point']:assert all(any(f==cap and not A&(1<<i) for i,f in enumerate(freq)) for A in irreducibles)
 assert {int(A) for A,x in mapping['irreducibles'].items() if x in vals}==set(irreducibles)
 if p['pin'] is not None:assert set(p['pin'])==F
 report={'verified':True,'family':sorted(F),'frequencies':freq,'irreducibles':sorted(irreducibles),'all_ordered_unions_checked':m*m,'counterexample':max(freq)*2<m,'scope':'Avoiding section only; no extension to55members asserted.'}
 (run/'independent_family_replay.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--model',type=Path,required=True);ap.add_argument('--run',type=Path,required=True);a=ap.parse_args();print(json.dumps(check(a.model,a.run),indent=2))
