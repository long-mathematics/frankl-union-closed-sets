#!/usr/bin/env python3
"""Two-worker exact g11 orbit campaign after prerequisite checks succeed."""
import concurrent.futures,datetime,hashlib,json,shutil,subprocess,sys,time
from pathlib import Path
from pysat.formula import CNF
from dual_types_binary import build
H=Path(__file__).resolve().parent
def ready(path):
 if not path.exists():return False
 r=json.loads(path.read_text());return r.get('proof_independently_checked') and r.get('trimmed_proof_independently_checked')
while not (ready(H/'maximal8_eight_triples_matching4_single_endpoint/result.json') or ready(H/'endpoint_incidence_only/result.json')):time.sleep(5)
assert json.loads((H/'fibre_invariant_checks.json').read_text())['all_checks_passed']
assert json.loads((H/'catalog_fibre_independent_replay.json').read_text())['all_finite_fibre_bounds_independently_replayed']
catalog=json.loads((H/'small_type_catalog.json').read_text());bounds=json.loads((H/'catalog_fibre_bounds.json').read_text());remaining={r['case_id'] for r in bounds['cases'] if r['exclusion'] is None}
outroot=H/'catalog_search';outroot.mkdir(exist_ok=True)
base,p,names=build(55,13,11,min_critical=8,min_size=3,irreducible_types=True,critical_pair=None,require_triple=True,exact_generators=True,minimum_pair_cuts=True,maximal_filter_cut=True,min_maximal=9,max_type_size=3,higher_deletions=True)
base.to_file(outroot/'base.cnf');(outroot/'base_parameters.json').write_text(json.dumps(p,indent=2)+'\n');(outroot/'base_mapping.json').write_text(json.dumps(names,indent=2)+'\n')
for name in ['catalog_search.py','dual_types_binary.py','binary_cardinality.py']:shutil.copyfile(H/name,outroot/name)
plan=[case for case in catalog['cases'] if case['case_id'] in remaining];plan.sort(key=lambda c:(-c['b']-c['c'],c['case_id']))
(outroot/'plan.json').write_text(json.dumps({'seconds_per_case':30,'workers':2,'prerequisite':'Checked maximal8 endpoint certificate (full55 or stronger incidence-only) plus five analytic exclusions; independently replayed catalogue fibre bounds.','cases':plan},indent=2)+'\n')
def run(case):
 name=f"case_{case['case_id']:03}";model=outroot/(name+'_model');out=outroot/name
 if (out/'result.json').exists():return {'case_id':case['case_id'],'result':json.loads((out/'result.json').read_text())}
 cnf=CNF(from_clauses=base.clauses);small=set(case['pairs']+case['singletons'])
 for T,x in names['types'].items():
  if T.bit_count()<=2:cnf.append([x if T in small else -x])
 model.mkdir(exist_ok=False);cnf.to_file(model/'instance.cnf');params={**p,'small_type_catalog_case':case,'variables':cnf.nv,'clauses':len(cnf.clauses)}
 for file,data in [('parameters.json',params),('mapping.json',names),('build_command.json',{'parent_cnf':'../base.cnf','case_id':case['case_id'],'cnf_sha256':hashlib.sha256((model/'instance.cnf').read_bytes()).hexdigest()})]:(model/file).write_text(json.dumps(data,indent=2)+'\n')
 cmd=[sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--parameters',str(model/'parameters.json'),'--mapping',str(model/'mapping.json'),'--out',str(out),'--kind','dual','--engine','kissat','--seconds','30']
 with (outroot/(name+'.launch.log')).open('w') as stream:rc=subprocess.run(cmd,stdout=stream,stderr=subprocess.STDOUT).returncode
 result=json.loads((out/'result.json').read_text()) if (out/'result.json').exists() else {'status':'error'}
 return {'case_id':case['case_id'],'wrapper_returncode':rc,'result':result}
results=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
 for future in concurrent.futures.as_completed([pool.submit(run,case) for case in plan]):
  r=future.result();results.append(r);(outroot/'results.json').write_text(json.dumps(results,indent=2)+'\n')
  print(datetime.datetime.now(datetime.timezone.utc).isoformat(),r['case_id'],r['result']['status'],r['result'].get('proof_independently_checked'),flush=True)
