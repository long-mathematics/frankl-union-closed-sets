#!/usr/bin/env python3
"""Reproduce both saved avoiding-generator sanity inputs byte for byte."""
import hashlib,json,sys
from pathlib import Path
H=Path(__file__).resolve().parent;ROOT=H.parents[1]
sys.path.insert(0,str(ROOT/'round4/full55_solver'))
from block_sat import build
from full55_generator_cut import add_irreducible_bound
from full55_avoiding_generators_cut import add_cut
root=H/'avoiding_generators_sanity';out=root/'rebuilt';out.mkdir(exist_ok=False);records=[]
for name,minimum in [('sat',3),('unsat',4)]:
    cnf,p,names=build(w=2,side=4,cap=8,min_size=1,extra_critical=1)
    rows=[row+[bool(bits&1),bool(bits&2)] for block,bits in [('L',0),('R',2),('S',1),('T',3)] for row in names['rows'][block]]
    info=add_irreducible_bound(cnf,rows,4)
    p.update(add_cut(cnf,rows,info['tag_variables'],minimum));p.update(variables=cnf.nv,clauses=len(cnf.clauses))
    names['order']={f'{i},{j}':v for (i,j),v in names['order'].items()}
    model=out/name;model.mkdir();cnf.to_file(model/'instance.cnf')
    for filename,data in [('parameters.json',p),('mapping.json',names)]:
        (model/filename).write_text(json.dumps(data,indent=2)+'\n')
    hashes={}
    for filename in ['instance.cnf','parameters.json','mapping.json']:
        actual=hashlib.sha256((model/filename).read_bytes()).hexdigest()
        assert actual==hashlib.sha256((root/(name+'_model')/filename).read_bytes()).hexdigest()
        hashes[filename]=actual
    records.append({'name':name,'verified':True,'sha256':hashes})
(root/'exact_rebuild.json').write_text(json.dumps(records,indent=2)+'\n');print('Both sanity inputs reproduce byte for byte.')
