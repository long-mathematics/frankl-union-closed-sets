#!/usr/bin/env python3
"""Run the six covered boundary orbits after the incidence probe releases CPU."""
import datetime,json,subprocess,sys,time
from pathlib import Path
H=Path(__file__).resolve().parent
while not (H/'incidence_g11_n13_bound55/result.json').exists():time.sleep(5)
cases=json.loads((H/'maximal8_cases.json').read_text());cases=[cases[-1]]+cases[:-1];plan=[]
for case in cases:
 model=Path(case['model']);out=H/('maximal8_'+case['name']);seconds=1800 if case['name']=='eight_triples_matching4_single_endpoint' else 180
 # The difficult endpoint case is also explicitly prioritized below.
 if case['name']=='eight_triples_matching4_single_isolate':seconds=180
 cmd=[sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--parameters',str(model/'parameters.json'),'--mapping',str(model/'mapping.json'),'--out',str(out),'--kind','dual','--engine','kissat','--seconds',str(seconds)]
 plan.append({'name':case['name'],'out':str(out),'seconds':seconds,'argv':cmd})
plan.sort(key=lambda task:task['name']!='eight_triples_matching4_single_endpoint')
(H/'maximal8_plan.json').write_text(json.dumps({'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'tasks':plan},indent=2)+'\n')
results=[]
for task in plan:
 with Path(task['out']+'.launch.log').open('w') as stream:r=subprocess.run(task['argv'],stdout=stream,stderr=subprocess.STDOUT)
 p=Path(task['out'])/'result.json';results.append({'name':task['name'],'wrapper_returncode':r.returncode,'result':json.loads(p.read_text()) if p.exists() else {'status':'error'}})
 (H/'maximal8_results.json').write_text(json.dumps(results,indent=2)+'\n');print(task['name'],results[-1]['result']['status'],flush=True)
