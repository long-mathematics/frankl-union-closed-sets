#!/usr/bin/env python3
"""Restore queued targets, without rerunning or overwriting completed work."""
import concurrent.futures,json,subprocess,sys,time
from pathlib import Path
H=Path(__file__).resolve().parent
def wait_final(folder):
 p=folder/'result.json'
 while True:
  if p.exists():
   r=json.loads(p.read_text())
   if 'proof_complete' in r:return r
  time.sleep(5)
def solve(name,model,kind,seconds,engine='kissat'):
 out=H/name
 if out.exists():return
 cmd=[sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--parameters',str(model/'parameters.json'),'--mapping',str(model/'mapping.json'),'--out',str(out),'--kind',kind,'--engine',engine,'--seconds',str(seconds)]
 with (H/(name+'.launch.log')).open('w') as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT)
def disjoint():
 wait_final(H/'g11_23_kissat_1800');solve('g11_33_kissat_1800',H/'g11_33_model','dual',1800)
def maximal8():
 r=wait_final(H/'maximal8_eight_triples_matching4_single_endpoint')
 assert r.get('proof_independently_checked') and r.get('trimmed_proof_independently_checked')
 for case in json.loads((H/'maximal8_cases.json').read_text()):
  if case['name']=='eight_triples_matching4_single_endpoint':continue
  solve('maximal8_'+case['name'],Path(case['model']),'dual',180)
def lifted():
 wait_final(H/'lifted_q8_kissat_1200');out=H/'lifted_q9_kissat_1200'
 if out.exists():return
 with (H/'lifted_q9_kissat_1200.launch.log').open('w') as f:subprocess.run([sys.executable,str(H/'run_lifted_section.py'),'--model',str(H/'lifted_q9_model'),'--out',str(out),'--engine','kissat','--seconds','1200'],stdout=f,stderr=subprocess.STDOUT)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
 for f in [pool.submit(disjoint),pool.submit(maximal8),pool.submit(lifted)]:f.result()
