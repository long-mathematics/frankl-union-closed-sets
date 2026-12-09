#!/usr/bin/env python3
"""Six complete small-type orbits when g11 has exactly8 maximal types."""
import hashlib,json,shutil,sys
from pathlib import Path
from pysat.formula import CNF
from dual_types_binary import build
H=Path(__file__).resolve().parent
cases=[
 {'name':'seven_triples_maxpair_to_isolate','triples':7,'pairs':[3,12,48,192,768,1025],'singles':[],'maximal_pairs':[1025]},
 {'name':'seven_triples_maxpair_between_edges','triples':7,'pairs':[3,12,48,192,768,5],'singles':[],'maximal_pairs':[5]},
 {'name':'eight_triples_matching5','triples':8,'pairs':[3,12,48,192,768],'singles':[],'maximal_pairs':[]},
 {'name':'eight_triples_path2_matching3','triples':8,'pairs':[3,6,24,96,384],'singles':[],'maximal_pairs':[]},
 {'name':'eight_triples_matching4_single_endpoint','triples':8,'pairs':[3,12,48,192],'singles':[1],'maximal_pairs':[]},
 {'name':'eight_triples_matching4_single_isolate','triples':8,'pairs':[3,12,48,192],'singles':[256],'maximal_pairs':[]},
]
base,p,names=build(55,13,11,min_critical=7,min_size=3,irreducible_types=True,critical_pair=None,require_triple=True,exact_min_size=False,exact_generators=True,minimum_pair_cuts=True,maximal_filter_cut=True,min_maximal=8,max_type_size=3,higher_deletions=True)
manifest=[]
for case in cases:
 cnf=CNF(from_clauses=base.clauses);selected=set(case['pairs']+case['singles']);X=names['types']
 for T,x in X.items():
  if T.bit_count()<=2:cnf.append([x if T in selected else -x])
 for P in case['pairs']:
  supers=[x for T,x in X.items() if T.bit_count()==3 and P&T==P]
  if P in case['maximal_pairs']:
   for x in supers:cnf.append([-x])
  else:cnf.append(supers)
 model=H/('maximal8_'+case['name']+'_model');model.mkdir(exist_ok=False);cnf.to_file(model/'instance.cnf')
 params={**p,'maximal8_case':case,'exact_maximal_types':8,'variables':cnf.nv,'clauses':len(cnf.clauses)}
 for name,data in [('parameters.json',params),('mapping.json',names),('build_command.json',{'argv':sys.argv,'cnf_sha256':hashlib.sha256((model/'instance.cnf').read_bytes()).hexdigest()})]:(model/name).write_text(json.dumps(data,indent=2)+'\n')
 for name in ['build_maximal8_cases.py','dual_types_binary.py','binary_cardinality.py']:shutil.copyfile(H/name,model/name)
 manifest.append({**case,'model':str(model),'cnf_sha256':hashlib.sha256((model/'instance.cnf').read_bytes()).hexdigest()})
 print(case['name'],cnf.nv,len(cnf.clauses),flush=True)
(H/'maximal8_cases.json').write_text(json.dumps(manifest,indent=2)+'\n')
