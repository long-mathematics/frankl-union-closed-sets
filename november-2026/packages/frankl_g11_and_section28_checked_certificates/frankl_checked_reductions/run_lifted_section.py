#!/usr/bin/env python3
"""Solve an original-type section lift and independently verify its family."""
import argparse,json,shutil,subprocess,sys
from pathlib import Path
H=Path(__file__).resolve().parent
def closure(gs):
 F={0}
 for G in gs:F|={A|G for A in tuple(F)}
 return F
def replay(model,run):
 p=json.loads((model/'parameters.json').read_text());mapping=json.loads((model/'mapping.json').read_text());v={int(x) for x in (run/'model.txt').read_text().split() if x not in ['v','0']}
 g=p['g'];n=p['n'];m=p['section_members'];cap=p['section_frequency_cap']
 types=sorted(int(R) for R,x in mapping['original_types'].items() if x in v);assert len(types)==n and p['isolated_type'] in types
 assert all(0<R<(1<<g) and R.bit_count()<=p['point_type_size_cap'] for R in types)
 for R in types:
  covered=0
  for S in types:
   if S!=R and S&R==S:covered|=S
  assert covered!=R
 T=p['isolated_type'];assert not any(R!=T and R&T==T for R in types)
 gs=[sum(1<<j for j,R in enumerate(types) if R&(1<<i)) for i in range(g)];assert len(set(gs))==g and min(G.bit_count() for G in gs)>=p['minimum_original_generator_size']
 F=closure(gs);irreducibles=[]
 for A in F-{0}:
  below=0
  for B in F:
   if B!=A and B&A==B:below|=B
  if below!=A:irreducibles.append(A)
 assert set(gs)==set(irreducibles)
 assert all(A|B in F for A in F for B in F)
 point=types.index(T);section={A for A in F if not A&(1<<point)};assert len(section)==m
 assert section==closure(gs[p['isolated_type_size']:])
 freq=[sum(bool(A&(1<<j)) for A in section) for j in range(n)];assert max(freq)<=cap
 assert min(A.bit_count() for A in section-{0})>=3
 projections={R>>p['isolated_type_size'] for R in types}-{0};assert projections=={int(P) for P,x in mapping['projected_types'].items() if x in v}
 assert closure(projections)=={int(U) for U,x in mapping['section_unions'].items() if x in v}
 fullfreq=[sum(bool(A&(1<<j)) for A in F) for j in range(n)]
 result={'verified':True,'original_types':types,'generators':gs,'full_family':sorted(F),'full_frequencies':fullfreq,'full_members':len(F),'section_family':sorted(section),'section_frequencies':freq,'full_ordered_unions_checked':len(F)**2,'section_ordered_unions_checked':m*m,'genuine_counterexample':2*max(fullfreq)<len(F),'scope':'Section lift; full family is not required to have55members or all frequencies<=27.'}
 (run/'independent_family_replay.json').write_text(json.dumps(result,indent=2)+'\n');return result
ap=argparse.ArgumentParser();ap.add_argument('--model',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--seconds',type=int,required=True);ap.add_argument('--engine',choices=['cadical195','kissat'],default='kissat');a=ap.parse_args()
cmd=[sys.executable,str(H/'native_run.py'),'--cnf',str(a.model/'instance.cnf'),'--parameters',str(a.model/'parameters.json'),'--mapping',str(a.model/'mapping.json'),'--out',str(a.out),'--kind','cnf','--engine',a.engine,'--seconds',str(a.seconds)]
subprocess.run(cmd,check=True);shutil.copyfile(__file__,a.out/'run_lifted_section.py');(a.out/'wrapper_command.json').write_text(json.dumps({'argv':sys.argv,'native':cmd},indent=2)+'\n')
r=json.loads((a.out/'result.json').read_text())
if r['status']=='sat':r['independent_lifted_family_replay']=replay(a.model,a.out)['verified'];(a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r,indent=2))
