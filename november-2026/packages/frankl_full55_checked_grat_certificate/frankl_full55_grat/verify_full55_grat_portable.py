#!/usr/bin/env python3
"""Freshly compile both checkers and verify the full55 theorem's finite inputs."""
import datetime,hashlib,json,subprocess,time
from pathlib import Path
H=Path(__file__).resolve().parent
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()
for name,expected in json.loads((H/'SHA256.json').read_text()).items():assert digest(H/name)==expected,name
out=H/'portable_replay';out.mkdir(exist_ok=True)
ml=out/'gratchk-fresh';cc=out/'drat-trim-fresh'
commands=[['mlton','-default-type','int64','-output',str(ml),str(H/'gratchk_source/gratchk.mlb')],
          ['cc','-std=c99','-D_GNU_SOURCE','-O2',str(H/'checker/drat-trim.c'),'-o',str(cc)]]
for i,cmd in enumerate(commands):
    with (out/f'compile_{i}.log').open('w') as log:subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT,check=True)
cmd=[str(ml),'unsat',str(H/'full55_ordered_cadical_7200/instance.cnf'),str(H/'full55_grat_j4/proof.gratl'),str(H/'full55_grat_j4/proof.gratp')]
start=time.monotonic()
with (out/'full55_grat.log').open('w') as log:p=subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT)
assert p.returncode==0 and 's VERIFIED UNSAT' in (out/'full55_grat.log').read_text()
records=[{'case':'full55','format':'GRAT','verified':True,'argv':cmd,'seconds':time.monotonic()-start}]
for case in json.loads((H/'prerequisite_cases.json').read_text()):
    cmd=[str(cc),str(H/case['cnf']),str(H/case['proof'])];start=time.monotonic()
    with (out/(case['name']+'.log')).open('w') as log:p=subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT)
    text=(out/(case['name']+'.log')).read_text()
    assert 's VERIFIED' in text and 's NOT VERIFIED' not in text and (p.returncode==0 or (p.returncode==1 and 'c trivial UNSAT' in text))
    records.append({'case':case['name'],'format':'DRAT','verified':True,'argv':cmd,'seconds':time.monotonic()-start})
r={'utc':datetime.datetime.now(datetime.UTC).isoformat(),'all_hashes_checked':True,'all_seven_certificates_checked':True,
   'compile_commands':commands,'results':records}
(out/'REPLAY_RESULT.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
