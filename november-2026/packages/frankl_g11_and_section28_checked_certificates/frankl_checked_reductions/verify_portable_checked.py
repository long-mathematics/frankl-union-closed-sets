#!/usr/bin/env python3
"""Portable proof replay: standard Python, a C compiler, exact saved CNFs."""
import argparse,concurrent.futures,datetime,hashlib,json,subprocess,time
from pathlib import Path

H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--workers',type=int,default=1)
ap.add_argument('--case',action='append',help='Replay only these case names, after checking all hashes.')
a=ap.parse_args();assert 1<=a.workers<=8
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()
for name,expected in json.loads((H/'SHA256.json').read_text()).items():
    assert digest(H/name)==expected,name
out=H/'portable_replay';out.mkdir(exist_ok=True)
checker=out/'drat-trim-fresh'
compile_cmd=['cc',str(H/'checker/drat-trim.c'),'-std=c99','-D_GNU_SOURCE','-O2','-o',str(checker)]
subprocess.run(compile_cmd,check=True)
cases=json.loads((H/'cases.json').read_text())
if a.case:
    assert set(a.case)<=set(c['name'] for c in cases)
    cases=[c for c in cases if c['name'] in a.case]
def check(case):
    assert digest(H/case['cnf'])==case['cnf_sha256']
    assert digest(H/case['proof'])==case['proof_sha256']
    cmd=[str(checker),str(H/case['cnf']),str(H/case['proof'])]
    start=time.monotonic()
    with (out/(case['name']+'.log')).open('w') as log:
        cp=subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT)
    text=(out/(case['name']+'.log')).read_text()
    # The unchanged upstream source leaves sts=ERROR on trivial UNSAT.
    # Accept that specific documented return-code bug only with both messages.
    ok='s VERIFIED' in text and 's NOT VERIFIED' not in text and (
        cp.returncode==0 or (cp.returncode==1 and 'c trivial UNSAT' in text))
    r={'name':case['name'],'verified':ok,'seconds':time.monotonic()-start,
       'argv':cmd,'returncode':cp.returncode,'cnf_sha256':case['cnf_sha256'],
       'proof_sha256':case['proof_sha256']}
    (out/(case['name']+'.json')).write_text(json.dumps(r,indent=2)+'\n')
    assert ok,case['name']
    return r
results=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool:
    futures=[pool.submit(check,c) for c in cases]
    for future in concurrent.futures.as_completed(futures):
        r=future.result();results.append(r);print(r['name'],'VERIFIED',round(r['seconds'],3),flush=True)
report={'utc':datetime.datetime.now(datetime.UTC).isoformat(),'all_hashes_checked':True,
        'all_requested_certificates_checked':True,'cases_checked':len(results),
        'workers':a.workers,'compile_argv':compile_cmd,'results':results}
(out/'REPLAY_RESULT.json').write_text(json.dumps(report,indent=2)+'\n')
