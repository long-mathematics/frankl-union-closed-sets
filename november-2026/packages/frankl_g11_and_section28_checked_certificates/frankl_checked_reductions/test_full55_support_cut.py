#!/usr/bin/env python3
import json,subprocess,sys
from pathlib import Path
from full55_support_cut import add_support_cut
H=Path(__file__).resolve().parent;sys.path.insert(0,str(H/'full55_sanity_replay'))
from block_sat import build
root=H/'support_cut_sanity';root.mkdir(exist_ok=False);reports=[]
fixed={'L':[0,1,2,3],'R':[0,1],'S':[1,3],'T':[1,3]}
for name,lower,expected,kwargs in [('boolean',3,True,dict(w=2,side=4,cap=8,min_size=1)),('dominated_positive',2,True,dict(w=2,side=2,cap=6,min_size=1,fixed_blocks=fixed)),('dominated_negative',3,False,dict(w=2,side=2,cap=6,min_size=1,fixed_blocks=fixed))]:
 cnf,p,names=build(**kwargs);cnf,p,names=add_support_cut(cnf,p,names,lower);names['order']={f'{i},{j}':v for (i,j),v in names['order'].items()};model=root/(name+'_model');out=root/name;model.mkdir();cnf.to_file(model/'instance.cnf')
 for f,data in [('parameters.json',p),('mapping.json',names)]:(model/f).write_text(json.dumps(data,indent=2)+'\n')
 cmd=[sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--parameters',str(model/'parameters.json'),'--mapping',str(model/'mapping.json'),'--out',str(out),'--kind','full55','--engine','kissat','--configuration','nofactor','--seconds','30']
 with (root/(name+'.launch.log')).open('w') as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=True)
 r=json.loads((out/'result.json').read_text());assert r['status']==('sat' if expected else 'unsat')
 if expected:
  F=r['independent_replay']['original_family'];section=[A for A in F if not A&4];union=0
  for A in section:union|=A
  assert union.bit_count()==lower;reports.append({'case':name,'status':'sat','independent_active_points':union.bit_count(),'all_family_unions_checked':len(F)**2})
 else:assert r['proof_independently_checked'] and r['trimmed_proof_independently_checked'];reports.append({'case':name,'status':'unsat','raw_and_trimmed_checked':True})
(root/'summary.json').write_text(json.dumps({'all_checks_passed':True,'cases':reports},indent=2)+'\n');print(json.dumps(reports))
