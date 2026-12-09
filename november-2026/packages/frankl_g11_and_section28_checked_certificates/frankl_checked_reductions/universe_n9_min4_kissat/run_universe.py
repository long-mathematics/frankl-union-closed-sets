#!/usr/bin/env python3
import argparse,json,shutil,subprocess,sys
from pathlib import Path
from replay_universe import check
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--model',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--seconds',type=int,required=True);ap.add_argument('--engine',choices=['cadical195','kissat'],default='cadical195');a=ap.parse_args()
cmd=[sys.executable,str(H/'native_run.py'),'--cnf',str(a.model/'instance.cnf'),'--parameters',str(a.model/'parameters.json'),'--mapping',str(a.model/'mapping.json'),'--out',str(a.out),'--kind','cnf','--engine',a.engine,'--seconds',str(a.seconds)]
subprocess.run(cmd,check=True)
for name in ['run_universe.py','replay_universe.py']:shutil.copyfile(H/name,a.out/name)
(a.out/'wrapper_command.json').write_text(json.dumps({'argv':sys.argv,'native':cmd},indent=2)+'\n')
r=json.loads((a.out/'result.json').read_text())
if r['status']=='sat':r['independent_family_replay']=check(a.model,a.out);(a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r,indent=2))
