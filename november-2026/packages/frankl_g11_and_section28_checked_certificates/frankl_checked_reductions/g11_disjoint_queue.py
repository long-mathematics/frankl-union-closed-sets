#!/usr/bin/env python3
"""Sequential disjoint-shape portfolio; three explicit orbits cover g11."""
import json,subprocess,sys
from pathlib import Path
H=Path(__file__).resolve().parent
plan=[]
for shape,engine in [('22','cadical195'),('23','kissat'),('33','kissat')]:
 model=H/f'g11_{shape}_model';out=H/f'g11_{shape}_{engine}_1800'
 cmd=[sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--parameters',str(model/'parameters.json'),'--mapping',str(model/'mapping.json'),'--out',str(out),'--kind','dual','--engine',engine,'--seconds','1800']
 plan.append({'shape':shape,'model':str(model),'out':str(out),'argv':cmd})
(H/'g11_disjoint_plan.json').write_text(json.dumps(plan,indent=2)+'\n')
results=[]
for task in plan:
 with Path(task['out']+'.launch.log').open('w') as f:r=subprocess.run(task['argv'],stdout=f,stderr=subprocess.STDOUT)
 result_path=Path(task['out'])/'result.json'
 results.append({'shape':task['shape'],'wrapper_returncode':r.returncode,'result':json.loads(result_path.read_text()) if result_path.exists() else {'status':'error'}})
 (H/'g11_disjoint_results.json').write_text(json.dumps(results,indent=2)+'\n')
 print(task['shape'],results[-1]['result']['status'],flush=True)
