#!/usr/bin/env python3
import json,subprocess,sys
from pathlib import Path
from pysat.formula import CNF,IDPool
from principal_ideal_abundance_cut import add_cut
H=Path(__file__).resolve().parent;root=H/'principal_ideal_sanity';root.mkdir(exist_ok=False);records=[]
for name,F,n,expected in [('boolean',list(range(16)),4,'sat'),
                         ('inactive_chain',[0,1,3,7],5,'sat'),
                         ('bad_pair',[0,1,2,4,7,15,23,27,29,30,31],5,'unsat')]:
    pool=IDPool();cnf=CNF();rows=[]
    for A in F:
        row=[pool.id() for i in range(n)];rows.append(row)
        for i,bit in enumerate(row):cnf.append([-bit if A>>i&1 else bit])
    params=add_cut(cnf,rows)
    ideals=[[B for B in F if B&A==B] for A in F]
    direct=all(len(S)<=1 or len(S)==len(F) or any(2*sum(A>>v&1 for A in S)>=len(S)
                   for v in range(n)) for S in ideals)
    assert direct==(expected=='sat')
    model=root/(name+'_model');model.mkdir();cnf.to_file(model/'instance.cnf')
    (model/'parameters.json').write_text(json.dumps(params,indent=2)+'\n')
    (model/'mapping.json').write_text(json.dumps({'complement_rows':rows,'pinned_original_family':F,'n':n},indent=2)+'\n')
    out=root/name;cmd=[sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),
       '--parameters',str(model/'parameters.json'),'--mapping',str(model/'mapping.json'),'--out',str(out),'--kind','cnf',
       '--engine','kissat','--configuration','nofactor','--seconds','30']
    with (root/(name+'.launch.log')).open('w') as f:p=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT)
    assert p.returncode==0;r=json.loads((out/'result.json').read_text());assert r['status']==expected
    if expected=='unsat':assert r['proof_independently_checked'] and r['trimmed_proof_independently_checked']
    else:
        values={int(s) for s in (out/'model.txt').read_text().split() if s not in ['v','0']}
        decoded=[sum(1<<i for i,v in enumerate(row) if -v in values) for row in rows];assert decoded==F
        assert all(A|B in F for A in F for B in F)
        (out/'family_replay.json').write_text(json.dumps({'family':F,'frequencies':[sum(A>>i&1 for A in F) for i in range(n)],
            'all_proper_principal_ideals_checked':True,'ideals':ideals},indent=2)+'\n')
    records.append({'case':name,'status':expected,'direct_property':direct,'independently_checked':True,'argv':cmd})
(root/'sanity_result.json').write_text(json.dumps({'all_passed':True,'cases':records},indent=2)+'\n');print('All three principal-ideal sanity cases pass.')
