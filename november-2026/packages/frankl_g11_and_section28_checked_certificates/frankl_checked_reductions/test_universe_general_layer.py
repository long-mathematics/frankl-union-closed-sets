#!/usr/bin/env python3
"""Exhaustively compare the new encoding with all normalized 3-point families."""
import hashlib,itertools,json,subprocess
from pathlib import Path
from pysat.solvers import Cadical195
from universe_section import build
H=Path(__file__).resolve().parent
out=H/'universe_general_layer_checks';out.mkdir(exist_ok=False);reports=[]
for mask in range(64):
 F={0,7}|{i+1 for i in range(6) if mask&(1<<i)}
 freq=[sum(bool(A&(1<<v)) for A in F) for v in range(3)]
 closed=all(A|B in F for A in F for B in F)
 cnf,p,mp=build(3,len(F),max(freq),1,0,False,sorted(F),False)
 stem=out/f'family_{mask:02}';cnf.to_file(str(stem)+'.cnf')
 with Cadical195(bootstrap_with=cnf.clauses,with_proof=True) as s:
  sat=s.solve();assert sat==closed
  if sat:
   vals=set(s.get_model());irred=[]
   for A in F-{0}:
    below=0
    for B in F:
     if A!=B and B&A==B:below|=B
    if below!=A:irred.append(A)
   assert {A for A,x in mp['irreducibles'].items() if x in vals}==set(irred)
   Path(str(stem)+'.model').write_text(' '.join(map(str,s.get_model()))+'\n')
  else:
   proof=Path(str(stem)+'.drat');proof.write_text('\n'.join(s.get_proof())+'\n')
   cmd=[str(H/'drat-trim-exitfix'),str(stem)+'.cnf',str(proof)]
   c=subprocess.run(cmd,capture_output=True,text=True);Path(str(stem)+'.check.log').write_text(c.stdout+c.stderr)
   assert c.returncode==0 and 's VERIFIED' in c.stdout
  reports.append({'mask':mask,'family':sorted(F),'union_closed':closed,'SAT':sat,'independent_all_unions_checked':len(F)**2 if sat else None,'independent_UNSAT_proof_checked':not sat,'cnf_sha256':hashlib.sha256(Path(str(stem)+'.cnf').read_bytes()).hexdigest()})
(out/'result.json').write_text(json.dumps({'families_checked':len(reports),'all_match':True,'records':reports},indent=2)+'\n')
print('All64families matched; every UNSAT proof independently checked, every SAT family and irreducible set directly replayed.')
