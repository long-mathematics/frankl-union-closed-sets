#!/usr/bin/env python3
"""Fresh native solve of an existing section CNF, with mandatory mathematical SAT replay."""
import argparse,json,shutil,subprocess,sys
from pathlib import Path
from replay_section_model import replay
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--model',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--seconds',type=int,required=True);ap.add_argument('--engine',choices=['cadical195','kissat'],default='cadical195');a=ap.parse_args()
cmd=[sys.executable,str(H/'native_run.py'),'--cnf',str(a.model/'instance.cnf'),'--out',str(a.out),'--kind','cnf','--engine',a.engine,'--seconds',str(a.seconds)]
subprocess.run(cmd,check=True)
for f in ['mapping.json','scope.json','parameters.json']:
 if (a.model/f).exists():shutil.copyfile(a.model/f,a.out/f)
shutil.copyfile(__file__,a.out/'run_section_existing.py');shutil.copyfile(H/'replay_section_model.py',a.out/'replay_section_model.py')
(a.out/'section_wrapper_command.json').write_text(json.dumps({'argv':sys.argv,'native_command_argv':cmd},indent=2)+'\n')
r=json.loads((a.out/'result.json').read_text())
if r['status']=='sat':
 checked=replay(a.model,a.out);r['independent_family_replay_checked']=checked['verified'];r['actual_frankl_counterexample']=checked['all_coordinates_strictly_rare'];(a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r,indent=2))
