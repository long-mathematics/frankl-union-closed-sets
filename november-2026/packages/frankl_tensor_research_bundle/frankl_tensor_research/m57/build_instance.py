#!/usr/bin/env python3
"""M57 necessary model: second-shell blocks and all proper-ideal abundance.

No generator-count, M55 frequency-band, or M55 support lower bound is used.
"""
import hashlib
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent/'sources'))
from block_shell_sat import build
from frequency_order import extend
from principal_ideal_abundance_cut import add_cut

H=Path(__file__).resolve().parent
cnf,p,names=build(w=11,side=15,neither_side=14,cap=28,min_size=3,extra_critical=1)
cnf,p,names=extend(cnf,p,names)
rows=[row+[bool(bits&1),bool(bits&2)]
      for block,bits in [('L',0),('R',2),('S',1),('T',3)] for row in names['rows'][block]]
p.update(add_cut(cnf,rows))
p.update(variables=cnf.nv,clauses=len(cnf.clauses),
         scope='Necessary conditions for a separating globally member-minimum counterexample of M57,n13 under the recorded second-shell normal form.',
         not_imposed=['M55 frequency band','generator count bound','M55 section support bound'])
out=H/'model';out.mkdir(exist_ok=False)
cnf.to_file(out/'instance.cnf')
names['order']={f'{i},{j}':v for (i,j),v in names['order'].items()}
for name,obj in [('parameters.json',p),('mapping.json',names)]:
    (out/name).write_text(json.dumps(obj,indent=2)+'\n')
report={'cnf_sha256':hashlib.sha256((out/'instance.cnf').read_bytes()).hexdigest(),
        'variables':cnf.nv,'clauses':len(cnf.clauses),'block_sizes':p['block_sizes']}
(out/'build_report.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report))
