#!/usr/bin/env python3
"""Give every unresolved maximal9 assignment a longer no-factor budget."""
import concurrent.futures,json,subprocess,sys,time
from pathlib import Path
from replay_incidence import replay
H=Path(__file__).resolve().parent;root=H/'maximal9_search'
while True:
 path=root/'results.json';results=json.loads(path.read_text()) if path.exists() else []
 if len(results)==32:break
 time.sleep(5)
todo=[r['assignment'] for r in results if r['result']['status']=='unknown']
(root/'retry_plan.json').write_text(json.dumps({'assignments':todo,'seconds':300,'workers':2,'configuration':'default with factor=false'},indent=2)+'\n')
def run(i):
 model=root/f'assignment_{i:02}_model';out=root/f'assignment_{i:02}_nofactor300';cmd=[sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--parameters',str(model/'parameters.json'),'--mapping',str(model/'mapping.json'),'--out',str(out),'--kind','cnf','--engine','kissat','--configuration','nofactor','--seconds','300']
 with (root/(out.name+'.launch.log')).open('w') as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=True)
 r=json.loads((out/'result.json').read_text())
 if r['status']=='sat':replay(out);r['independent_family_replay_checked']=True;(out/'result.json').write_text(json.dumps(r,indent=2)+'\n')
 return {'assignment':i,'result':r}
reports=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
 for future in concurrent.futures.as_completed([pool.submit(run,i) for i in todo]):
  r=future.result();reports.append(r);(root/'retry_results.json').write_text(json.dumps(reports,indent=2)+'\n');print(r['assignment'],r['result']['status'],r['result'].get('proof_complete'),flush=True)
