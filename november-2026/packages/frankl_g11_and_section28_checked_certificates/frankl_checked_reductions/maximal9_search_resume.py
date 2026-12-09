#!/usr/bin/env python3
"""Complete maximal9 partition; incidence-only SAT plus product cuts."""
import concurrent.futures,hashlib,itertools,json,shutil,subprocess,sys,time
from pathlib import Path
from pysat.formula import CNF,IDPool
from binary_cardinality import BinaryCardinality
from frequency_order import count_bits,greater_equal
from replay_incidence import replay
H=Path(__file__).resolve().parent;root=H/'maximal9_search';root.mkdir(exist_ok=True)
catalog=json.loads((H/'small_type_catalog.json').read_text())['cases'];bounds={r['case_id']:r for r in json.loads((H/'catalog_fibre_bounds.json').read_text())['cases']}
plan=[];total=surplus_excluded=fibre_excluded=0
for case in catalog:
 k=9-case['triples']
 if not 0<=k<=case['b']:continue
 for maximal in itertools.combinations(case['pairs'],k):
  total+=1;nonmax=set(case['pairs'])-set(maximal)
  lower=[sum(T>>i&1 for T in case['pairs'])+sum(T>>i&1 for T in nonmax)+sum(T>>i&1 for T in case['singletons']) for i in range(11)]
  if sum(max(0,d-3) for d in lower)>case['surplus']:surplus_excluded+=1;continue
  if bounds[case['case_id']]['exclusion']:fibre_excluded+=1;continue
  plan.append({'case_id':case['case_id'],'maximal_pairs':list(maximal),'small_type_case':case})
assert len(plan)==32 and total==1319 and surplus_excluded==1236 and fibre_excluded==51
old=json.loads((H/'maximal9_partition.json').read_text())['remaining_assignments'];assert [(x['case_id'],x['maximal_pairs']) for x in plan]==[(x['case_id'],x['maximal_pairs']) for x in old]
(root/'plan.json').write_text(json.dumps({'total_assignments':total,'surplus_excluded':surplus_excluded,'fibre_excluded':fibre_excluded,'remaining':plan,'seconds_per_case':30,'workers':2},indent=2)+'\n')
base=H/'incidence_g11_n13_bound55_model';mapping=json.loads((base/'mapping.json').read_text());X={int(T):x for T,x in mapping['types'].items()};Y={int(U):y for U,y in mapping['members'].items()};p=json.loads((base/'parameters.json').read_text())
for f in ['maximal9_search_resume.py','replay_incidence.py','binary_cardinality.py','frequency_order.py']:shutil.copyfile(H/f,root/f)
def run(item):
 i,item=item;case=item['small_type_case'];name=f'assignment_{i:02}';model=root/(name+'_model');out=root/name
 if out.exists():
  while True:
   f=out/'result.json'
   if f.exists():
    r=json.loads(f.read_text())
    if 'proof_complete' in r:return {'assignment':i,'case_id':case['case_id'],'result':r}
   time.sleep(3)
 cnf=CNF(from_file=base/'instance.cnf');small=set(case['pairs']+case['singletons'])
 for T,x in X.items():
  if T.bit_count()<=2:cnf.append([x if T in small else -x])
 for P in case['pairs']:
  supers=[x for T,x in X.items() if T.bit_count()==3 and T&P==P]
  if P in item['maximal_pairs']:
   for x in supers:cnf.append([-x])
  else:cnf.append(supers)
 pool=IDPool(start_from=cnf.nv+1);b=BinaryCardinality(pool,cnf);groups={}
 for j in range(11):groups.setdefault(tuple(bool(T>>j&1) for T in sorted(small)),[]).append(j)
 sums=[count_bits(b,[x for T,x in X.items() if T>>j&1],8) for j in range(11)]
 for group in groups.values():
  for j,k in zip(group,group[1:]):greater_equal(b,sums[k],sums[j])
 projection=bounds[case['case_id']]['projection_members'];z=sum(1<<j for j in bounds[case['case_id']]['zero_projection_generators']);b.add([y for U,y in Y.items() if U&z==U],55//projection,'atmost')
 params={**p,'small_type_catalog_case':case,'maximal_pairs':item['maximal_pairs'],'exact_maximal_types':9,'generator_size_order_groups':list(groups.values()),'zero_block_product_bound':{'projection_members':projection,'index_mask':z,'internal_closure_atmost':55//projection},'variables':cnf.nv,'clauses':len(cnf.clauses)}
 model.mkdir();cnf.to_file(model/'instance.cnf')
 for f,data in [('parameters.json',params),('mapping.json',mapping),('build_command.json',{'argv':sys.argv,'assignment':i,'base_sha256':hashlib.sha256((base/'instance.cnf').read_bytes()).hexdigest(),'cnf_sha256':hashlib.sha256((model/'instance.cnf').read_bytes()).hexdigest()})]:(model/f).write_text(json.dumps(data,indent=2)+'\n')
 cmd=[sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--parameters',str(model/'parameters.json'),'--mapping',str(model/'mapping.json'),'--out',str(out),'--kind','cnf','--engine','kissat','--seconds','30','--configuration','nofactor']
 with (root/(name+'.launch.log')).open('w') as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=True)
 r=json.loads((out/'result.json').read_text())
 if r['status']=='sat':replay(out);r['independent_family_replay_checked']=True;(out/'result.json').write_text(json.dumps(r,indent=2)+'\n')
 return {'assignment':i,'case_id':case['case_id'],'result':r}
prior=json.loads((root/'results.json').read_text()) if (root/'results.json').exists() else []
results_by_id={r['assignment']:r for r in prior}
ordered_plan=sorted(enumerate(plan),key=lambda pair:(root/f'assignment_{pair[0]:02}').exists())
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
 for future in concurrent.futures.as_completed([pool.submit(run,p) for p in ordered_plan]):
  r=future.result();results_by_id[r['assignment']]=r;(root/'results.json').write_text(json.dumps([results_by_id[k] for k in sorted(results_by_id)],indent=2)+'\n');print(r['assignment'],r['result']['status'],r['result'].get('proof_complete'),flush=True)
