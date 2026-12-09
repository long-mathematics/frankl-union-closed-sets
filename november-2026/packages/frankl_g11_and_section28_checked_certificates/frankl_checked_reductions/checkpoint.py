#!/usr/bin/env python3
import collections,datetime,json
from pathlib import Path
H=Path(__file__).resolve().parent
def result(name):
 p=H/name/'result.json';return json.loads(p.read_text()) if p.exists() else {'status':'RUNNING_OR_PENDING'}
def checked(name):
 r=result(name);return bool(r.get('proof_independently_checked') and r.get('trimmed_proof_independently_checked'))
runs={str(p.parent.relative_to(H)):json.loads(p.read_text()) for p in H.rglob('result.json') if not any(part.startswith('portable_') for part in p.relative_to(H).parts) and json.loads(p.read_text()).get('status')}
remaining_shapes=[];accepted_case_certificates={}
case_sources=[([2,2,0],['g11_22_maximal9_nofactor_1200','g11_22_maximal9_deletions_kissat_1800']),([2,3,0],['g11_23_maximal9_nofactor_900','g11_23_kissat_1800']),([3,3,0],['g11_33_maximal9_nofactor_1200','g11_33_kissat_1800'])]
for shape,names in case_sources:
 accepted=[name for name in names if checked(name)]
 if not accepted:remaining_shapes.append(shape)
 else:accepted_case_certificates[str(shape)]=accepted
maximal9_checked=[i for i in range(32) if checked(f'maximal9_search/assignment_{i:02}') or checked(f'maximal9_search/assignment_{i:02}_nofactor300')]
full55_checked=checked('full55_ordered_cadical_7200')
full55_pending=result('full55_ordered_cadical_7200').get('status')=='unsat' and not full55_checked
memory=[json.loads(line) for line in (H/'memory_samples.jsonl').read_text().splitlines() if line.strip()]
state={'updated_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'campaign_active':True,'conjecture_resolved':False,'counterexample_found':False,'full55_status':'EXCLUDED_UNDER_STATED_MINIMALITY' if full55_checked else 'UNRESOLVED_PENDING_CERTIFICATE' if full55_pending else 'UNRESOLVED','g11_status':'UNRESOLVED' if remaining_shapes else 'EXCLUDED_UNDER_STATED_MINIMALITY','minimum_actual_generators_in_normalized_M55':11 if remaining_shapes else 12,'scope':'Separating globally member-minimum, secondarily support-minimum, empty normalized, M55 n13.',
 'first_remaining_minimum_member_case':{'M':57 if full55_checked else 55,'n':13},
 'M57_caution':'No M55-specific frequency band, section bound, or generator-count bound is transferred to M57.',
 'g11_minimum_maximal_types':10 if len(maximal9_checked)==32 else 9 if (checked('maximal8_eight_triples_matching4_single_endpoint') or checked('endpoint_incidence_only')) else 8,
 'g11_critical_pair_shapes_remaining':remaining_shapes,
 'g11_checked_case_certificates':accepted_case_certificates,
 'minimum_active_points_in_isolated_section':9 if checked('universe_n8_anchor_kissat') else 8,
 'catalog_orbits':184,'catalog_orbits_excluded_by_replayed_surplus_fibre_invariants':66,
 'catalog_remaining_before_SAT':118,'results':runs,
 'maximal9_partition':{'preliminary_assignments':1319,'surplus_excluded':1236,'fibre_excluded':51,'remaining_before_SAT':32,'independently_checked_UNSAT_assignments':maximal9_checked},
 'sharp_seven_active_point_bound':{'maximum_members':4,'independent_exact_replay':str(H/'seven_point_size_bound/independent_exact_replay.json'),'scope':'Normalized union-closed, all nonempty sizes at least3, all frequencies at most half. Equal columns allowed.'},
 'memory':{'samples':len(memory),'minimum_available_GiB':min(s['available_kib'] for s in memory)/1048576,'maximum_sampled_research_RSS_GiB':max(sum(p['rss_kib'] for p in s['processes']) for s in memory)/1048576},
 'interruption_recovery':'recovery_plan_attempt2.json; saved solvers continued, wrappers and proof checkers restored. First recovery bug preserved, corrected path sanity-checked.',
 'proof_policy':'A raw UNSAT status with either check flag false is pending and excludes nothing computationally. UNKNOWN remains unresolved.',
 'review':'Mathematical self-audit, independent standalone proof checks and independent finite-enumeration replays; no external peer-review or proof-assistant claim.'}
catalog_results=H/'catalog_search/results.json'
if catalog_results.exists():state['catalog_search_results']=json.loads(catalog_results.read_text())
(H/'RESEARCH_STATUS_LOCAL.json').write_text(json.dumps(state,indent=2)+'\n')
print(json.dumps({'utc':state['updated_utc'],'maximal_type_lower_bound':state['g11_minimum_maximal_types'],'active_section_support_lower_bound':state['minimum_active_points_in_isolated_section'],'result_counts':dict(collections.Counter(r['status'] for r in runs.values())),'memory':state['memory']},indent=2))
