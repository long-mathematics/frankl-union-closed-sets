#!/usr/bin/env python3
"""Convert a DRAT proof, then independently validate GRAT with extracted ML code."""
import argparse,datetime,hashlib,json,subprocess,time
from pathlib import Path
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--cnf',type=Path,required=True);ap.add_argument('--proof',type=Path,required=True)
ap.add_argument('--out',type=Path,required=True);ap.add_argument('--threads',type=int,default=1);ap.add_argument('--binary',action='store_true')
a=ap.parse_args();a.cnf=a.cnf.resolve();a.proof=a.proof.resolve();a.out=a.out.resolve();a.out.mkdir(exist_ok=False)
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()
gen=H/'grat_setup/bin/gratgen';checker=H/'grat_setup/bin/gratchk'
cmd=[str(gen),str(a.cnf),str(a.proof),'-j',str(a.threads),'-l',str(a.out/'proof.gratl'),'-o',str(a.out/'proof.gratp')]
if a.binary:cmd.append('-b')
record={'started_utc':datetime.datetime.now(datetime.UTC).isoformat(),'generator_argv':cmd,
        'cnf_sha256':digest(a.cnf),'raw_drat_sha256':digest(a.proof),'threads':a.threads,
        'generator_sha256':digest(gen),'checker_sha256':digest(checker)}
(a.out/'command.json').write_text(json.dumps(record,indent=2)+'\n');start=time.monotonic()
with (a.out/'generator.log').open('w') as f:
    cp=subprocess.run(['/usr/bin/time','-v','-o',str(a.out/'generator_resources.log')]+cmd,stdout=f,stderr=subprocess.STDOUT)
r={**record,'generator_returncode':cp.returncode,'generator_seconds':time.monotonic()-start,'independently_checked':False}
(a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n')
if cp.returncode==0:
    cmd2=[str(checker),'unsat',str(a.cnf),str(a.out/'proof.gratl'),str(a.out/'proof.gratp')];start=time.monotonic()
    with (a.out/'checker.log').open('w') as f:
        cc=subprocess.run(['/usr/bin/time','-v','-o',str(a.out/'checker_resources.log')]+cmd2,stdout=f,stderr=subprocess.STDOUT)
    r.update(checker_argv=cmd2,checker_returncode=cc.returncode,checker_seconds=time.monotonic()-start,
             independently_checked=cc.returncode==0 and 's VERIFIED UNSAT' in (a.out/'checker.log').read_text(),
             gratl_sha256=digest(a.out/'proof.gratl'),gratp_sha256=digest(a.out/'proof.gratp'))
    (a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r,indent=2))
