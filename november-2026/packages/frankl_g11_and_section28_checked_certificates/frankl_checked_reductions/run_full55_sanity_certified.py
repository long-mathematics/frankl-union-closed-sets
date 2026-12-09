#!/usr/bin/env python3
"""Preserve and independently replay all four frozen full55 sanity cases."""
import hashlib,json,subprocess,sys
from pathlib import Path
H=Path(__file__).resolve().parent;sys.path.insert(0,str(H/'full55_sanity_replay'))
from block_sat import build
cases=[('Boolean_4_coordinates',True,dict(w=2,side=4,cap=8,min_size=1,extra_critical=1)),('Boolean_pair_cap7',False,dict(w=2,side=4,cap=7,min_size=1,extra_critical=0)),('fixed_closed_10_row_family',True,dict(w=2,side=2,cap=6,min_size=1,extra_critical=0,fixed_blocks={'L':[0,1,2,3],'R':[0,3],'S':[0,3],'T':[0,3]})),('missing_R_intersection',False,dict(w=2,side=2,cap=10,min_size=1,extra_critical=0,fixed_blocks={'L':[0,1,2,3],'R':[1,2],'S':[0,3],'T':[0,3]}))]
root=H/'full55_sanity_certified';root.mkdir(exist_ok=False);results=[]
for name,expected,kwargs in cases:
 cnf,p,names=build(**kwargs);mapping={'rows':names['rows'],'order':{f'{i},{j}':v for (i,j),v in names['order'].items()}};model=root/(name+'_model');out=root/name;model.mkdir();cnf.to_file(model/'instance.cnf')
 for f,data in [('parameters.json',p),('mapping.json',mapping),('build_command.json',{'argv':sys.argv,'kwargs':kwargs,'cnf_sha256':hashlib.sha256((model/'instance.cnf').read_bytes()).hexdigest()})]:(model/f).write_text(json.dumps(data,indent=2)+'\n')
 cmd=[sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--parameters',str(model/'parameters.json'),'--mapping',str(model/'mapping.json'),'--out',str(out),'--kind','full55','--engine','kissat','--seconds','30']
 with (root/(name+'.launch.log')).open('w') as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=True)
 r=json.loads((out/'result.json').read_text());assert r['status']==('sat' if expected else 'unsat')
 if expected:assert 'original_family' in r['independent_replay']
 else:assert r['proof_independently_checked'] and r['trimmed_proof_independently_checked']
 results.append({'name':name,'status':r['status'],'independently_checked':True})
(root/'summary.json').write_text(json.dumps({'all_checks_passed':True,'cases':results},indent=2)+'\n');print(json.dumps(results))
