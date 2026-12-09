#!/usr/bin/env python3
"""Check the cut on every normalized3-point closed family and every target."""
import itertools,json,subprocess
from pathlib import Path
from pysat.formula import CNF
from pysat.solvers import Cadical195
from full55_generator_cut import add_irreducible_bound
from common_row_cut import add_cut
H=Path(__file__).resolve().parent;out=H/'common_row_cut_checks';out.mkdir(exist_ok=False);results=[]
for mask in range(64):
 F=sorted({0,7}|{i+1 for i in range(6) if mask&(1<<i)})
 if not all(A|B in F for A in F for B in F):continue
 irr=[]
 for A in F[1:]:
  below=0
  for B in F:
   if B!=A and B&A==B:below|=B
  if below!=A:irr.append(A)
 rows=[[not bool(A&(1<<v)) for v in range(3)] for A in F]
 for target in range(1,len(F)):
  for minimum in [len(irr),len(irr)+1]:
   cnf=CNF();tags=add_irreducible_bound(cnf,rows,0)['tag_variables'];add_cut(cnf,rows,target,tags,minimum)
   expected=F[target] not in irr or len(irr)>=minimum
   name=f'family{mask}_target{F[target]}_min{minimum}';cnf.to_file(out/(name+'.cnf'))
   with Cadical195(bootstrap_with=cnf.clauses,with_proof=True) as s:
    sat=s.solve();assert sat==expected
    if sat:(out/(name+'.model')).write_text(' '.join(map(str,s.get_model()))+'\n')
    else:
     (out/(name+'.drat')).write_text('\n'.join(s.get_proof())+'\n')
     r=subprocess.run([str(H/'drat-trim-exitfix'),str(out/(name+'.cnf')),str(out/(name+'.drat'))],capture_output=True,text=True)
     (out/(name+'.check.log')).write_text(r.stdout+r.stderr);assert r.returncode==0 and 's VERIFIED' in r.stdout
    results.append({'family':F,'target':F[target],'minimum':minimum,'SAT':sat,'expected':expected,'actual_irreducibles':irr,'independent_certificate_checked':not sat})
summary={'all_checks_passed':True,'checks':len(results),'records':results};(out/'result.json').write_text(json.dumps(summary,indent=2)+'\n');print('Passed',len(results),'family/target/threshold checks; all UNSAT certificates independently checked.')
