#!/usr/bin/env python3
"""New g11 disjoint cases with the now-certified nine-maximal-type bound."""
import concurrent.futures,hashlib,json,shutil,subprocess,sys
from pathlib import Path
from dual_types_binary import build
H=Path(__file__).resolve().parent
r=json.loads((H/'endpoint_incidence_only/result.json').read_text());assert r['proof_independently_checked'] and r['trimmed_proof_independently_checked']
assert json.loads((H/'endpoint_enumeration_independent_replay.json').read_text())['all_checks_passed']
jobs=[]
for label,pair,outname in [('22',[3,12],'g11_22_maximal9_deletions_kissat_1800'),('33',[7,56],'g11_33_kissat_1800')]:
 model=H/f'g11_{label}_maximal9_deletions_model';out=H/outname
 assert not out.exists()
 cnf,p,mapping=build(55,13,11,min_critical=8,min_size=3,irreducible_types=True,critical_pair=pair,require_triple=True,exact_generators=True,minimum_pair_cuts=True,maximal_filter_cut=True,min_maximal=9,max_type_size=3,higher_deletions=True)
 p['maximal9_justification']='Five analytic maximal8 exclusions plus independently enumerated endpoint minimum255 and checked incidence-only endpoint DRAT.'
 model.mkdir(exist_ok=False);cnf.to_file(model/'instance.cnf')
 for f,data in [('parameters.json',p),('mapping.json',mapping),('build_command.json',{'argv':sys.argv,'cnf_sha256':hashlib.sha256((model/'instance.cnf').read_bytes()).hexdigest()})]:(model/f).write_text(json.dumps(data,indent=2)+'\n')
 for f in ['strong_disjoint.py','dual_types_binary.py','binary_cardinality.py']:shutil.copyfile(H/f,model/f)
 jobs.append((model,out))
def run(job):
 model,out=job;cmd=[sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--parameters',str(model/'parameters.json'),'--mapping',str(model/'mapping.json'),'--out',str(out),'--kind','dual','--engine','kissat','--seconds','1800']
 with (H/(out.name+'.strong_launch.log')).open('w') as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(run,jobs))
