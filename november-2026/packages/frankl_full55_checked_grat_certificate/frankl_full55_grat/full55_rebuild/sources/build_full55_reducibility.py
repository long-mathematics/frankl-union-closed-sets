#!/usr/bin/env python3
"""Require the unique common residual row to have size >=6 or be reducible."""
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import sys
from pysat.formula import IDPool
from binary_cardinality import BinaryCardinality,neg

ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
source=ROOT/'runs/local_campaign_20261124/strengthen_full55.py'
spec=importlib.util.spec_from_file_location('strong',source);strong=importlib.util.module_from_spec(spec);spec.loader.exec_module(strong)
out=HERE/'model_full55_reducibility';out.mkdir(exist_ok=False)
cnf,p,names=strong.strengthen(*strong.build(frequency_band=True),section=True,edges=True,maximal_band=True,residual_min4=True)
start=len(cnf.clauses);pool=IDPool(start_from=cnf.nv+1);helper=BinaryCardinality(pool,cnf)
w=p['ordinary_coordinates'];q=names['rows']['L'][-1]
big=pool.id();helper.add([neg(v) for v in q],4,'atleast',gate=big)
flat=[(b,i,row,bits) for b,bits in [('L',0),('R',2),('S',1),('T',3)] for i,row in enumerate(names['rows'][b])
      if not (b=='L' and i in [0,w+1]) and not (b=='T' and i==p['side_size']-1)]
choices=[big]
for a,(ba,ia,left,abits) in enumerate(flat):
    for bb,ib,right,bbits in flat[a+1:]:
        if abits&bbits:continue
        s=pool.id();choices.append(s)
        for u,l,r in zip(q,left,right):
            helper.clause(-s,neg(u),l);helper.clause(-s,neg(u),r);helper.clause(-s,neg(l),neg(r),u)
helper.clause(*choices)
p.update(variables=cnf.nv,clauses=len(cnf.clauses),common_residual_large_or_reducible=True,
         common_residual_irreducible_minimum_size=6,new_decomposition_choices=len(choices)-1,
         new_decomposition_clauses=len(cnf.clauses)-start)
cnf.to_file(out/'instance.cnf')
mapping={'rows':names['rows'],'order':{f'{i},{j}':v for (i,j),v in names['order'].items()}}
for file,data in [('parameters.json',p),('mapping.json',mapping),('build_command.json',{'argv':sys.argv,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'cnf_sha256':hashlib.sha256((out/'instance.cnf').read_bytes()).hexdigest()})]:
    (out/file).write_text(json.dumps(data,indent=2)+'\n')
shutil.copyfile(__file__,out/'build_full55_reducibility.py');shutil.copyfile(source,out/'previous_strengthener.py');shutil.copyfile(HERE/'binary_cardinality.py',out/'binary_cardinality.py')
print(json.dumps(p,indent=2))
