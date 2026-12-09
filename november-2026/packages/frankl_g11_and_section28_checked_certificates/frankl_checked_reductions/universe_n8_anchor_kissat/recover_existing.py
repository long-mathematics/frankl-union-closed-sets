#!/usr/bin/env python3
"""Resume supervision/verification of preserved runs after a UI interruption."""
import argparse,datetime,json,os,re,shutil,signal,subprocess,time
from pathlib import Path
from types import SimpleNamespace
from native_run import finish
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);ap.add_argument('--kind',choices=['full55','dual','cnf'],required=True);ap.add_argument('--pid',type=int);ap.add_argument('--model',type=Path);ap.add_argument('--replay',choices=['section','universe','lift']);a=ap.parse_args();a.out=a.out.resolve()
command=json.loads((a.out/'command.json').read_text());started=datetime.datetime.fromisoformat(command['started_utc']);deadline=started.timestamp()+command['wall_limit_seconds'];signalled=False
(a.out/'recovery_command.json').write_text(json.dumps({'argv':__import__('sys').argv,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'preserved_solver_pid':a.pid,'reason':'Tool-turn interruption killed wrapper/checker processes but detached solver processes survived.'},indent=2)+'\n')
shutil.copyfile(__file__,a.out/'recover_existing.py');shutil.copyfile(H/'native_run.py',a.out/'recovery_native_run.py')
def alive():
 if a.pid is None:return False
 try:
  text=(Path('/proc')/str(a.pid)/'cmdline').read_bytes().replace(b'\0',b' ').decode(errors='replace')
  return str(a.out/'instance.cnf') in text
 except OSError:return False
while alive():
 if time.time()>deadline and not signalled:os.kill(a.pid,signal.SIGINT);signalled=True
 time.sleep(2)
resources=a.out/'resources.log'
for _ in range(15):
 stats=resources.read_text() if resources.exists() else ''
 if 'Exit status:' in stats or 'Command terminated by signal' in stats:break
 time.sleep(1)
match=re.search(r'Exit status:\s*(\d+)',stats);rc=int(match.group(1)) if match else None
log=(a.out/'solver.log').read_text(errors='replace')
if 'Command terminated by signal' in stats:rc=None
previous=a.out/'result.json'
if previous.exists():
 old=json.loads(previous.read_text());seconds=old.get('wall_seconds')
 shutil.copyfile(previous,a.out/'result_before_recovery.json')
else:seconds=None
if seconds is None:
 elapsed=re.search(r'Elapsed \(wall clock\) time \(h:mm:ss or m:ss\):\s*([\d:.]+)',stats)
 if elapsed:
  seconds=0
  for part in elapsed.group(1).split(':'):seconds=60*seconds+float(part)
 else:seconds=time.time()-started.timestamp()
for name in ['proof_check.log','checker_resources.log','trimmed_check.log','trimmed.drat']:
 p=a.out/name
 if p.exists():shutil.move(p,a.out/('interrupted_'+name))
finish(SimpleNamespace(out=a.out,kind=a.kind),rc,time.monotonic()-seconds,signalled)
r=json.loads((a.out/'result.json').read_text())
if r['status']=='sat' and a.replay:
 if a.replay=='section':
  from replay_section_model import replay
  checked=replay(a.model,a.out)
 elif a.replay=='universe':
  from replay_universe import check
  checked=check(a.model,a.out)
 else:
  from replay_lifted_section import replay
  checked=replay(a.model,a.out)
 r['independent_recovery_family_replay_checked']=checked['verified']
 (a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps({'out':str(a.out),'status':r['status'],'checked':r.get('proof_independently_checked'),'trimmed_checked':r.get('trimmed_proof_independently_checked')},indent=2))
