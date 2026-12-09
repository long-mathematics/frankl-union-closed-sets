#!/usr/bin/env python3
"""Four orbit probes for the stronger frequency-free incidence invariant."""
import concurrent.futures,hashlib,json,shutil,subprocess,sys
from pathlib import Path
from pysat.formula import CNF,IDPool
from binary_cardinality import BinaryCardinality
from frequency_order import count_bits,greater_equal
from pair_union_bound import replay as unused_pair_replay
H=Path(__file__).resolve().parent;root=H/'incidence_catalog_probe';root.mkdir(exist_ok=False)
base=H/'incidence_g11_n13_bound55_model';mapping=json.loads((base/'mapping.json').read_text());X={int(T):x for T,x in mapping['types'].items()};p=json.loads((base/'parameters.json').read_text());cases=json.loads((H/'small_type_catalog.json').read_text())['cases'][:4]
def run(case):
 name=f"case_{case['case_id']:03}";model=root/(name+'_model');out=root/name;cnf=CNF(from_file=base/'instance.cnf');small=sorted(case['pairs']+case['singletons'])
 for T,x in X.items():
  if T.bit_count()<=2:cnf.append([x if T in small else -x])
 groups={}
 for i in range(11):groups.setdefault(tuple(bool(T>>i&1) for T in small),[]).append(i)
 pool=IDPool(start_from=cnf.nv+1);b=BinaryCardinality(pool,cnf)
 sums=[count_bits(b,[x for T,x in X.items() if T>>i&1],8) for i in range(11)]
 for group in groups.values():
  for i,j in zip(group,group[1:]):greater_equal(b,sums[j],sums[i])
 params={**p,'small_type_catalog_case':case,'generator_size_order_groups':list(groups.values()),'variables':cnf.nv,'clauses':len(cnf.clauses)}
 model.mkdir();cnf.to_file(model/'instance.cnf')
 for f,data in [('parameters.json',params),('mapping.json',mapping),('build_command.json',{'parent_cnf_sha256':hashlib.sha256((base/'instance.cnf').read_bytes()).hexdigest(),'cnf_sha256':hashlib.sha256((model/'instance.cnf').read_bytes()).hexdigest(),'argv':sys.argv})]:(model/f).write_text(json.dumps(data,indent=2)+'\n')
 shutil.copyfile(__file__,model/'incidence_catalog_probe.py')
 cmd=[sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--parameters',str(model/'parameters.json'),'--mapping',str(model/'mapping.json'),'--out',str(out),'--kind','cnf','--engine','kissat','--seconds','60']
 with (root/(name+'.launch.log')).open('w') as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=True)
 r=json.loads((out/'result.json').read_text())
 if r['status']=='sat':
  vals={int(x) for x in (out/'model.txt').read_text().split() if x not in ['v','0']};ts=[T for T,x in X.items() if x in vals];assert len(ts)==13 and {T for T in ts if T.bit_count()<=2}==set(small)
  for T in ts:
   below=0
   for R in ts:
    if R!=T and R&T==R:below|=R
   assert below!=T
  gs=[sum(1<<j for j,T in enumerate(ts) if T>>i&1) for i in range(11)];assert len(set(gs))==11 and min(G.bit_count() for G in gs)>=3
  for G in gs:
   below=0
   for R in gs:
    if R!=G and R&G==R:below|=R
   assert below!=G
  F={0}
  for G in gs:F.update(A|G for A in tuple(F))
  assert len(F)<=55 and all(A|B in F for A in F for B in F)
  for group in groups.values():assert [gs[i].bit_count() for i in group]==sorted(gs[i].bit_count() for i in group)
  freq=[sum(A>>i&1 for A in F) for i in range(13)]
  (out/'independent_family_replay.json').write_text(json.dumps({'verified':True,'types':ts,'generators':gs,'family':sorted(F),'frequencies':freq,'genuine_counterexample':2*max(freq)<len(F),'all_ordered_unions_checked':len(F)**2},indent=2)+'\n')
 return {'case_id':case['case_id'],'result':r}
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(run,cases))
(root/'results.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps([{'case_id':r['case_id'],'status':r['result']['status']} for r in results]))
