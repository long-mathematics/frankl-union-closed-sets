#!/usr/bin/env python3
"""Hash all preserved evidence and independently check every certificate."""
import hashlib,json,subprocess,time
from pathlib import Path
H=Path(__file__).resolve().parent
for name,expected in json.loads((H/'SHA256.json').read_text()).items():
 assert hashlib.sha256((H/name).read_bytes()).hexdigest()==expected,name
checker=H/'checker'/'drat-trim-rebuilt'
subprocess.run(['cc',str(H/'checker/drat-trim.c'),'-std=c99','-D_GNU_SOURCE','-O2','-o',str(checker)],check=True)
results=[]
for case in json.loads((H/'cases.json').read_text()):
 cmd=[str(checker),str(H/case['cnf']),str(H/case['proof'])];start=time.monotonic();cp=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
 (H/case['name']/'portable_check.log').write_text(cp.stdout)
 ok=cp.returncode==0 and 's VERIFIED' in cp.stdout
 results.append({'name':case['name'],'verified':ok,'seconds':time.monotonic()-start,'returncode':cp.returncode})
 assert ok,case['name']
result={'all_hashes_checked':True,'all_six_certificates_checked':True,'results':results}
(H/'REPLAY_RESULT.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
