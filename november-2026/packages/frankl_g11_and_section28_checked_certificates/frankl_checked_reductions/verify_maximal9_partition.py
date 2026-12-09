#!/usr/bin/env python3
"""Independent marked-graph coverage and certificate-status audit."""
import hashlib,json
from pathlib import Path
H=Path(__file__).resolve().parent;root=H/'maximal9_search';catalog=json.loads((H/'small_type_catalog.json').read_text())['cases'];bounds={r['case_id']:r for r in json.loads((H/'catalog_fibre_bounds.json').read_text())['cases']};expected=set();total=surplus=fibre=0
assert json.loads((H/'catalog_fibre_independent_replay.json').read_text())['all_finite_fibre_bounds_independently_replayed']
for case in catalog:
 pairs=case['pairs'];a=13-len(pairs)-len(case['singletons']);epsilon=6-len(pairs)-2*len(case['singletons'])
 for mask in range(1<<len(pairs)):
  if a+mask.bit_count()!=9:continue
  total+=1;maximal=tuple(sorted(pairs[j] for j in range(len(pairs)) if mask>>j&1));loads=[]
  for v in range(11):
   small_load=sum(P>>v&1 for P in pairs)+sum(S>>v&1 for S in case['singletons'])
   distinct_required_triples=sum(P>>v&1 for j,P in enumerate(pairs) if not mask>>j&1)
   loads.append(small_load+distinct_required_triples)
  if sum(max(0,L-3) for L in loads)>epsilon:surplus+=1;continue
  if bounds[case['case_id']]['exclusion'] is not None:fibre+=1;continue
  expected.add((case['case_id'],maximal))
plan=json.loads((root/'plan.json').read_text())['remaining'];actual={(r['case_id'],tuple(sorted(r['maximal_pairs']))) for r in plan};assert len(plan)==len(actual)==32 and actual==expected
checked=[]
for i,row in enumerate(plan):
 possibilities=[root/f'assignment_{i:02}_nofactor300',root/f'assignment_{i:02}'];accepted=None
 for out in possibilities:
  p=out/'result.json'
  if not p.exists():continue
  r=json.loads(p.read_text())
  if r.get('proof_independently_checked') and r.get('trimmed_proof_independently_checked'):
   assert r['status']=='unsat'
   model=root/f'assignment_{i:02}_model';assert hashlib.sha256((model/'instance.cnf').read_bytes()).hexdigest()==r['cnf_sha256']==hashlib.sha256((out/'instance.cnf').read_bytes()).hexdigest()
   params=json.loads((model/'parameters.json').read_text());assert params['exact_maximal_types']==9 and params['small_type_catalog_case']['case_id']==row['case_id'] and params['maximal_pairs']==row['maximal_pairs']
   accepted={'assignment':i,'case_id':row['case_id'],'run':str(out.relative_to(H)),'cnf_sha256':r['cnf_sha256'],'trimmed_sha256':r['trimmed_sha256']};break
  # An UNKNOWN result never satisfies the acceptance condition.
 assert accepted is not None,i
 checked.append(accepted)
assert (total,surplus,fibre)==(1319,1236,51)
report={'all_coverage_checks_passed':True,'preliminary_marked_assignments':total,'surplus_excluded':surplus,'previously_replayed_fibre_excluded':fibre,'remaining_assignments_all_independently_checked_UNSAT':len(checked),'checked_cases':checked}
(H/'maximal9_partition_independent_replay.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='checked_cases'}))
