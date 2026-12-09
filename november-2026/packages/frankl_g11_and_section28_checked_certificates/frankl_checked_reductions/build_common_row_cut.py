#!/usr/bin/env python3
import hashlib,json,shutil,sys
from pathlib import Path
from pysat.formula import CNF
from full55_generator_cut import add_irreducible_bound
from frequency_order import extend as order_extend
from common_row_cut import add_cut
H=Path(__file__).resolve().parent;OLD=H.parent/'local_campaign2_20261124';base=OLD/'model_full55_reducibility'
cnf=CNF(from_file=base/'instance.cnf');p=json.loads((base/'parameters.json').read_text());names=json.loads((base/'mapping.json').read_text())
rows=[row+[bool(bits&1),bool(bits&2)] for block,bits in [('L',0),('R',2),('S',1),('T',3)] for row in names['rows'][block]]
start=len(cnf.clauses);tags=add_irreducible_bound(cnf,rows,11)['tag_variables']
p.update(minimum_actual_irreducibles=11,actual_irreducible_cut_clauses=len(cnf.clauses)-start,variables=cnf.nv,clauses=len(cnf.clauses))
cnf,p,names=order_extend(cnf,p,names)
out=H/'full55_commonrow_g12_model';out.mkdir(exist_ok=False);cnf.to_file(out/'rebuilt_parent.cnf')
expected=hashlib.sha256((OLD/'model_full55_g11lower_ordered/instance.cnf').read_bytes()).hexdigest();actual=hashlib.sha256((out/'rebuilt_parent.cnf').read_bytes()).hexdigest();assert actual==expected
cut=add_cut(cnf,rows,len(names['rows']['L'])-1,tags,12)
p.update(common_residual_reducible_or_minimum_irreducibles=12,variables=cnf.nv,clauses=len(cnf.clauses));names['common_residual_new_cut']=cut
cnf.to_file(out/'instance.cnf')
for name,data in [('parameters.json',p),('mapping.json',names),('build_command.json',{'argv':sys.argv,'parent_rebuild_sha256':actual,'parent_rebuild_byte_exact':True,'cnf_sha256':hashlib.sha256((out/'instance.cnf').read_bytes()).hexdigest()})]:(out/name).write_text(json.dumps(data,indent=2)+'\n')
for name in ['build_common_row_cut.py','common_row_cut.py','full55_generator_cut.py','frequency_order.py','binary_cardinality.py']:shutil.copyfile(H/name,out/name)
print(json.dumps({'parent_rebuild_byte_exact':True,'variables':cnf.nv,'clauses':len(cnf.clauses)}))
