#!/usr/bin/env python3
import json
from pathlib import Path
import subprocess
import sys
H=Path(__file__).resolve().parent
sys.path.insert(0,str(H/'sources'))
from block_shell_sat import build
from frequency_order import extend
from principal_ideal_abundance_cut import add_cut

runner='/home/clong/frankl_local_handoff/runs/local_campaign3_20261124/native_run.py'
fixed={'L':[0,1,2,3],'R':[0,1,3],'S':[0,1,3],'T':[0,3]}
bad={**fixed,'R':[1,2,3]}
out=H/'sanity';out.mkdir(exist_ok=False)
records=[]
for name,cap,pins,expected in [('asymmetric_positive',7,fixed,'sat'),
                              ('asymmetric_cap_negative',6,fixed,'unsat'),
                              ('asymmetric_closure_negative',7,bad,'unsat')]:
    cnf,p,names=build(w=2,side=3,neither_side=2,cap=cap,min_size=1,extra_critical=0,fixed_blocks=pins)
    cnf,p,names=extend(cnf,p,names)
    rows=[row+[bool(bits&1),bool(bits&2)]
          for block,bits in [('L',0),('R',2),('S',1),('T',3)] for row in names['rows'][block]]
    p.update(add_cut(cnf,rows));p.update(variables=cnf.nv,clauses=len(cnf.clauses))
    model=out/(name+'_model');model.mkdir();cnf.to_file(model/'instance.cnf')
    names['order']={f'{i},{j}':v for (i,j),v in names['order'].items()}
    for fn,obj in [('parameters.json',p),('mapping.json',names)]:
        (model/fn).write_text(json.dumps(obj,indent=2)+'\n')
    cmd=[sys.executable,runner,'--cnf',str(model/'instance.cnf'),'--parameters',str(model/'parameters.json'),
         '--mapping',str(model/'mapping.json'),'--out',str(out/name),'--kind','full55',
         '--engine','cadical195','--seconds','30']
    with (out/(name+'.launch.log')).open('w') as f:
        cp=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT)
    assert cp.returncode==0
    result=json.loads((out/name/'result.json').read_text())
    assert result['status']==expected
    if expected=='unsat':
        assert result['proof_independently_checked'] and result['trimmed_proof_independently_checked']
    else:
        F=result['independent_replay']['original_family']
        for A in F:
            ideal=[B for B in F if A&B==B]
            assert len(ideal)<=1 or len(ideal)==len(F) or any(2*sum(B>>i&1 for B in ideal)>=len(ideal) for i in range(p['n']))
    records.append({'case':name,'status':expected,'independently_checked':True})
(out/'report.json').write_text(json.dumps({'all_passed':True,'cases':records},indent=2)+'\n')
print(json.dumps(records))
