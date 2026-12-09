#!/usr/bin/env python3
"""Ask whether the remaining maximal8 shape alone forces more than55 sets."""
import hashlib,json,shutil,subprocess,sys
from pathlib import Path
from pysat.formula import CNF
H=Path(__file__).resolve().parent;parent=H/'incidence_g11_n13_bound55_model';model=H/'endpoint_incidence_only_model';out=H/'endpoint_incidence_only'
cnf=CNF(from_file=parent/'instance.cnf');p=json.loads((parent/'parameters.json').read_text());mapping=json.loads((parent/'mapping.json').read_text());X={int(T):x for T,x in mapping['types'].items()};pairs=[3,12,48,192];singles=[1];small=set(pairs+singles)
for T,x in X.items():
 if T.bit_count()<=2:cnf.append([x if T in small else -x])
for P in pairs:cnf.append([x for T,x in X.items() if T.bit_count()==3 and P&T==P])
model.mkdir(exist_ok=False);cnf.to_file(model/'instance.cnf');p.update(fixed_pairs=pairs,fixed_singletons=singles,all_pairs_nonmaximal=True,variables=cnf.nv,clauses=len(cnf.clauses))
for name,data in [('parameters.json',p),('mapping.json',mapping),('build_command.json',{'argv':sys.argv,'parent_sha256':hashlib.sha256((parent/'instance.cnf').read_bytes()).hexdigest(),'cnf_sha256':hashlib.sha256((model/'instance.cnf').read_bytes()).hexdigest()})]:(model/name).write_text(json.dumps(data,indent=2)+'\n')
shutil.copyfile(__file__,model/'source.py')
subprocess.run([sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--parameters',str(model/'parameters.json'),'--mapping',str(model/'mapping.json'),'--kind','cnf','--out',str(out),'--engine','kissat','--seconds','1200'],check=True)
r=json.loads((out/'result.json').read_text())
if r['status']=='sat':
 vals={int(v) for v in (out/'model.txt').read_text().split() if v not in ['v','0']};types=sorted(T for T,x in X.items() if x in vals);assert len(types)==13
 assert {T for T in types if T.bit_count()<=2}==small
 assert all(any(P!=T and P&T==P for T in types) for P in pairs)
 for T in types:
  below=0
  for R in types:
   if R!=T and R&T==R:below|=R
  assert below!=T
 gs=[sum(1<<j for j,T in enumerate(types) if T&(1<<i)) for i in range(11)];assert len(set(gs))==11 and all(G.bit_count()==3 for G in gs)
 F={0}
 for G in gs:F|={A|G for A in tuple(F)}
 assert len(F)<=55 and all(A|B in F for A in F for B in F)
 actual=[]
 for A in F-{0}:
  below=0
  for B in F:
   if B!=A and B&A==B:below|=B
  if below!=A:actual.append(A)
 assert set(actual)==set(gs)
 freq=[sum(bool(A&(1<<i)) for A in F) for i in range(13)]
 check={'verified':True,'types':types,'generators':gs,'family':sorted(F),'members':len(F),'frequencies':freq,'all_ordered_unions_checked':len(F)**2,'genuine_counterexample':2*max(freq)<len(F),'scope':'Incidence-only candidate; rarity was not imposed.'};(out/'independent_family_replay.json').write_text(json.dumps(check,indent=2)+'\n')
print(json.dumps(r,indent=2))
