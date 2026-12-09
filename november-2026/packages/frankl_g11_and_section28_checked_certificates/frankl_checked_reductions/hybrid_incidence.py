#!/usr/bin/env python3
"""Share selected types between full dual closure and two-union equality models."""
import argparse,hashlib,json,shutil,subprocess,sys
from pathlib import Path
from pysat.formula import CNF
from replay_incidence import replay
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--sanity',action='store_true');a=ap.parse_args()
g,n,bound=(4,4,6) if a.sanity else (11,13,55)
base=H/f'incidence_g{g}_n{n}_bound{bound}_anchor_ordered_model';pair=H/f'pair_union_g{g}_n{n}_bound{bound}_model'
name='hybrid_incidence_sanity' if a.sanity else 'hybrid_incidence_g11';model=H/(name+'_model');out=H/name
cnf=CNF(from_file=base/'instance.cnf');p=json.loads((base/'parameters.json').read_text());mapping=json.loads((base/'mapping.json').read_text());pairmap=json.loads((pair/'mapping.json').read_text());assert mapping['types']==pairmap['types']
shared=max(mapping['types'].values());offset=cnf.nv-shared
def translate(v):return v if abs(v)<=shared else (abs(v)+offset)*(1 if v>0 else -1)
paircnf=CNF(from_file=pair/'instance.cnf')
for c in paircnf.clauses:cnf.append([translate(v) for v in c])
p.update(two_generator_union_count_atmost=bound,variables=cnf.nv,clauses=len(cnf.clauses),hybrid='Shared selected types; full dual closure and at-most-two-generator unions.')
model.mkdir(exist_ok=False);cnf.to_file(model/'instance.cnf')
for f,data in [('parameters.json',p),('mapping.json',mapping),('build_command.json',{'argv':sys.argv,'parents':[{'path':str(x/'instance.cnf'),'sha256':hashlib.sha256((x/'instance.cnf').read_bytes()).hexdigest()} for x in [base,pair]],'cnf_sha256':hashlib.sha256((model/'instance.cnf').read_bytes()).hexdigest()})]:(model/f).write_text(json.dumps(data,indent=2)+'\n')
for f in ['hybrid_incidence.py','replay_incidence.py']:shutil.copyfile(H/f,model/f)
subprocess.run([sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--parameters',str(model/'parameters.json'),'--mapping',str(model/'mapping.json'),'--out',str(out),'--kind','cnf','--engine','kissat','--seconds','10' if a.sanity else '900'],check=True)
r=json.loads((out/'result.json').read_text())
if r['status']=='sat':replay(out);r['independent_family_replay_checked']=True;(out/'result.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r,indent=2))
