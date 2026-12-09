#!/usr/bin/env python3
"""Independent forward traversal of the saved full55 raw proof."""
import datetime,hashlib,json,subprocess,time
from pathlib import Path
H=Path(__file__).resolve().parent;run=H/'full55_ordered_cadical_7200'
out=H/'full55_forward_check';out.mkdir(exist_ok=False)
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()
cmd=[str(H/'drat-trim-original'),str(run/'instance.cnf'),str(run/'proof.drat'),'-f','-b','-w','-t','3600','-C','-l',str(out/'trimmed.drat')]
metadata={'started_utc':datetime.datetime.now(datetime.UTC).isoformat(),'argv':cmd,
          'cnf_sha256':digest(run/'instance.cnf'),'raw_proof_sha256':digest(run/'proof.drat'),
          'checker_sha256':digest(H/'drat-trim-original'),'mode':'forward UNSAT, unmodified upstream checker'}
(out/'command.json').write_text(json.dumps(metadata,indent=2)+'\n');start=time.monotonic()
with (out/'raw_check.log').open('w') as f:
    p=subprocess.run(['/usr/bin/time','-v','-o',str(out/'resources.log')]+cmd,stdout=f,stderr=subprocess.STDOUT)
text=(out/'raw_check.log').read_text(errors='replace');ok=p.returncode==0 and 's VERIFIED' in text
r={'raw_independently_checked':ok,'returncode':p.returncode,'seconds':time.monotonic()-start,**metadata}
(out/'result.json').write_text(json.dumps(r,indent=2)+'\n')
if ok and (out/'trimmed.drat').exists():
    cmd2=[str(H/'drat-trim-original'),str(run/'instance.cnf'),str(out/'trimmed.drat')]
    with (out/'trimmed_check.log').open('w') as f:q=subprocess.run(cmd2,stdout=f,stderr=subprocess.STDOUT)
    r.update(trimmed_independently_checked=q.returncode==0 and 's VERIFIED' in (out/'trimmed_check.log').read_text(),
             trimmed_check_argv=cmd2,trimmed_sha256=digest(out/'trimmed.drat'))
    (out/'result.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r,indent=2))
