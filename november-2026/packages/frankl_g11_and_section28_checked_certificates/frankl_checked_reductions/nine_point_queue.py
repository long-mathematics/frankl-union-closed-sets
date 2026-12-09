#!/usr/bin/env python3
"""Complete two-way minimum-size split of the nine-active-point section."""
import json,subprocess,sys,time
from pathlib import Path
H=Path(__file__).resolve().parent
while True:
 r=json.loads((H/'universe_n8_anchor_kissat/result.json').read_text())
 if r.get('proof_independently_checked') and r.get('trimmed_proof_independently_checked'):break
 time.sleep(5)
for size in [4,3]:
 name=f'universe_n9_min{size}';model=H/(name+'_model');out=H/(name+'_kissat')
 build=[sys.executable,str(H/'universe_section.py'),'--n','9','--minimum',str(size),'--anchor-size',str(size),'--out',str(model)]
 with (H/(name+'.build.log')).open('w') as f:subprocess.run(build,stdout=f,stderr=subprocess.STDOUT,check=True)
 cmd=[sys.executable,str(H/'run_universe.py'),'--model',str(model),'--out',str(out),'--engine','kissat','--seconds','900']
 with (H/(name+'.launch.log')).open('w') as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=True)
