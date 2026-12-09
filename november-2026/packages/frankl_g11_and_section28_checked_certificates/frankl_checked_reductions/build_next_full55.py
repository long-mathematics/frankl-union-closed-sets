#!/usr/bin/env python3
"""Prepare the next generator-independent model only after g11 is certified."""
import hashlib,json,shutil,sys
from pathlib import Path
from pysat.formula import CNF
from full55_generator_cut import add_irreducible_bound
from frequency_order import extend
from full55_support_cut import add_support_cut
from full55_avoiding_generators_cut import add_cut as avoiding_cut
H=Path(__file__).resolve().parent;OLD=H.parent/'local_campaign2_20261124';accepted=[]
for names in [['g11_22_maximal9_nofactor_1200','g11_22_maximal9_deletions_kissat_1800'],['g11_23_maximal9_nofactor_900','g11_23_kissat_1800'],['g11_33_maximal9_nofactor_1200','g11_33_kissat_1800']]:
 found=False
 for name in names:
  p=H/name/'result.json'
  if not p.exists():continue
  r=json.loads(p.read_text())
  if r.get('proof_independently_checked') and r.get('trimmed_proof_independently_checked'):
   accepted.append({'run':name,'cnf_sha256':r['cnf_sha256'],'trimmed_sha256':r['trimmed_sha256']});found=True;break
 assert found,'g11 case proof still pending; do not build with a premature bound'
r=json.loads((H/'universe_n8_anchor_kissat/result.json').read_text());assert r['proof_independently_checked'] and r['trimmed_proof_independently_checked']
base=OLD/'model_full55_reducibility';cnf=CNF(from_file=base/'instance.cnf');p=json.loads((base/'parameters.json').read_text());names=json.loads((base/'mapping.json').read_text());rows=[row+[bool(bits&1),bool(bits&2)] for block,bits in [('L',0),('R',2),('S',1),('T',3)] for row in names['rows'][block]]
start=len(cnf.clauses);info=add_irreducible_bound(cnf,rows,12);p.update(minimum_actual_irreducibles=12,actual_irreducible_cut_clauses=len(cnf.clauses)-start,variables=cnf.nv,clauses=len(cnf.clauses));cnf,p,names=extend(cnf,p,names);cnf,p,names=add_support_cut(cnf,p,names,9)
p.update(avoiding_cut(cnf,rows,info['tag_variables'],8));p.update(variables=cnf.nv,clauses=len(cnf.clauses))
out=H/'model_full55_g12_support9_avoid8_ordered';out.mkdir(exist_ok=False);cnf.to_file(out/'instance.cnf')
for f,data in [('parameters.json',p),('mapping.json',names),('build_command.json',{'argv':sys.argv,'parent_cnf_sha256':hashlib.sha256((base/'instance.cnf').read_bytes()).hexdigest(),'cnf_sha256':hashlib.sha256((out/'instance.cnf').read_bytes()).hexdigest(),'checked_g11_case_dependencies':accepted,'checked_support_dependency':{'run':'universe_n8_anchor_kissat','cnf_sha256':r['cnf_sha256'],'trimmed_sha256':r['trimmed_sha256']}})]: (out/f).write_text(json.dumps(data,indent=2)+'\n')
for f in ['build_next_full55.py','full55_avoiding_generators_cut.py','full55_support_cut.py','full55_generator_cut.py','frequency_order.py','binary_cardinality.py']:shutil.copyfile(H/f,out/f)
print(json.dumps({'prepared_generator_independent_model':str(out),'minimum_actual_generators':12,'minimum_isolated_section_support':9,'variables':cnf.nv,'clauses':len(cnf.clauses)}))
