#!/usr/bin/env python3
"""Third disjoint critical-pair shape with strong cuts and RUP-oriented proof."""
import hashlib,json,shutil,subprocess,sys
from pathlib import Path
from dual_types_binary import build
H=Path(__file__).resolve().parent;model=H/'g11_23_maximal9_deletions_model';out=H/'g11_23_maximal9_nofactor_900'
r=json.loads((H/'endpoint_incidence_only/result.json').read_text());assert r['proof_independently_checked'] and r['trimmed_proof_independently_checked']
cnf,p,mapping=build(55,13,11,min_critical=8,min_size=3,irreducible_types=True,critical_pair=[3,28],require_triple=True,exact_generators=True,minimum_pair_cuts=True,maximal_filter_cut=True,min_maximal=9,max_type_size=3,higher_deletions=True)
p['maximal9_justification']='Five analytic maximal8 exclusions and independently replayed endpoint minimum255.';model.mkdir(exist_ok=False);cnf.to_file(model/'instance.cnf')
for f,data in [('parameters.json',p),('mapping.json',mapping),('build_command.json',{'argv':sys.argv,'cnf_sha256':hashlib.sha256((model/'instance.cnf').read_bytes()).hexdigest()})]:(model/f).write_text(json.dumps(data,indent=2)+'\n')
for f in ['strong23_nofactor.py','dual_types_binary.py','binary_cardinality.py']:shutil.copyfile(H/f,model/f)
subprocess.run([sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--parameters',str(model/'parameters.json'),'--mapping',str(model/'mapping.json'),'--out',str(out),'--kind','dual','--engine','kissat','--configuration','nofactor','--seconds','900'],check=True)
