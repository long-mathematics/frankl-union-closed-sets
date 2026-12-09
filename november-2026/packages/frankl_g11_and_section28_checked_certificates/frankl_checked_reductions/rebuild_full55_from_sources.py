#!/usr/bin/env python3
"""Rebuild the full55 input through every archived construction stage."""
import ast, hashlib, importlib.util, json, sys
from pathlib import Path
from pysat.formula import IDPool

H=Path(__file__).resolve().parent
source=H/'full55_rebuild'/'sources'
out=H/'full55_rebuild'/'rebuilt'
out.mkdir(exist_ok=False)
sys.path.insert(0,str(source))
def module(name):
    spec=importlib.util.spec_from_file_location(name,source/(name+'.py'))
    m=importlib.util.module_from_spec(spec);sys.modules[name]=m
    spec.loader.exec_module(m);return m
block=module('block_sat');strong=module('strengthen_full55')
from binary_cardinality import BinaryCardinality,neg
tree=ast.parse((source/'build_full55_reducibility.py').read_text())
body=[];collect=False
for node in tree.body:
    if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Tuple):
        if [getattr(t,'id',None) for t in node.targets[0].elts]==['cnf','p','names']:
            collect=True
    if collect and isinstance(node,ast.Expr) and isinstance(node.value,ast.Call):
        f=node.value.func
        if isinstance(f,ast.Attribute) and f.attr=='to_file':break
    if collect:body.append(node)
assert collect and body
ns={'strong':strong,'IDPool':IDPool,'BinaryCardinality':BinaryCardinality,'neg':neg}
exec(compile(ast.Module(body=body,type_ignores=[]),str(source/'build_full55_reducibility.py'),'exec'),ns)
cnf,p,names=ns['cnf'],ns['p'],ns['names']
stages=[]
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
cnf.to_file(out/'reducibility.cnf')
stages.append({'stage':'reducibility','sha256':digest(out/'reducibility.cnf')})
from full55_generator_cut import extend as generators
from frequency_order import extend as order
cnf,p,names=generators(cnf,p,names,11)
cnf,p,names=order(cnf,p,names)
cnf.to_file(out/'instance.cnf')
mapping={'rows':names['rows'],'order':{f'{i},{j}':v for (i,j),v in names['order'].items()}}
for filename,data in [('parameters.json',p),('mapping.json',mapping)]:
    (out/filename).write_text(json.dumps(data,indent=2)+'\n')
reference=H/'full55_ordered_cadical_7200'
checks={f:digest(out/f)==digest(reference/f) for f in ['instance.cnf','parameters.json','mapping.json']}
assert all(checks.values()),checks
result={'all_exact_byte_rebuilds_passed':True,'checks':checks,'cnf_sha256':digest(out/'instance.cnf'),
        'sources':{f.name:digest(f) for f in sorted(source.glob('*.py'))},'stages':stages,'argv':sys.argv}
(H/'full55_rebuild'/'rebuild_verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
