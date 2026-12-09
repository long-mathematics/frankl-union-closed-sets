#!/usr/bin/env python3
"""Replay the new section identities and all saved principal-ideal sanity cases."""
import hashlib,json,subprocess,sys
from pathlib import Path
H=Path(__file__).resolve().parent
for name,expected in json.loads((H/'SHA256.json').read_text()).items():
    assert hashlib.sha256((H/name).read_bytes()).hexdigest()==expected,name
out=H/'portable_replay';out.mkdir(exist_ok=True)
checker=out/'drat-trim';cmd=['cc','-std=c99','-D_GNU_SOURCE','-O2',str(H/'checker/drat-trim.c'),'-o',str(checker)]
with (out/'compile.log').open('w') as log:subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT,check=True)
# The direct count replay writes its deterministic JSON beside its source.
subprocess.run([sys.executable,str(H/'replay_two_point_invariant.py')],check=True,stdout=subprocess.DEVNULL)
records=[]
for case in json.loads((H/'principal_ideal_sanity/sanity_result.json').read_text())['cases']:
    p=H/'principal_ideal_sanity'/case['case'];r=json.loads((p/'result.json').read_text())
    if r['status']=='sat':
        model={int(x) for x in (p/'model.txt').read_text().split() if x not in ['v','0']}
        assert not any(-v in model for v in model)
        for line in (p/'instance.cnf').read_text().splitlines():
            if line.startswith(('p','c')):continue
            clause=[int(x) for x in line.split()];assert clause[-1]==0 and any(x in model for x in clause[:-1])
        mapping=json.loads((p/'mapping.json').read_text());n=mapping['n']
        F=[sum(1<<i for i,v in enumerate(row) if -v in model) for row in mapping['complement_rows']]
        assert F==mapping['pinned_original_family'] and len(F)==len(set(F)) and 0 in F
        assert all(A|B in F for A in F for B in F)
        for A in F:
            S=[B for B in F if B&A==B]
            assert len(S)<=1 or len(S)==len(F) or any(2*sum(B>>v&1 for B in S)>=len(S) for v in range(n))
        records.append({'case':case['case'],'status':'sat','all_CNF_clauses_and_family_unions_checked':True})
    else:
        assert r['status']=='unsat'
        for proof in ['proof.drat','trimmed.drat']:
            cmd=[str(checker),str(p/'instance.cnf'),str(p/proof)]
            log=out/(case['case']+'_'+proof+'.log')
            with log.open('w') as f:q=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT)
            text=log.read_text()
            assert 's VERIFIED' in text and 's NOT VERIFIED' not in text
            assert q.returncode==0 or (q.returncode==1 and 'c trivial UNSAT' in text)
        records.append({'case':case['case'],'status':'unsat','raw_and_trimmed_independently_checked':True})
(out/'REPLAY_RESULT.json').write_text(json.dumps({'all_passed':True,'results':records},indent=2)+'\n')
print('All section-hierarchy direct replays and saved sanity certificates passed.')
