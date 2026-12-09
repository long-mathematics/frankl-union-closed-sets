#!/usr/bin/env python3
"""Build the exact six-case status/certificate manifest; never turn UNKNOWN into UNSAT."""
import hashlib
import json
from pathlib import Path
import subprocess

BASE=Path(__file__).resolve().parent
CASES=[
 ('22_overlap0','pair_22_overlap0_strong',3,12),
 ('22_overlap1','pair_22_overlap1_strong',3,5),
 ('23_overlap0','pair_23_overlap0_strong',3,28),
 ('23_overlap1','pair_23_overlap1',3,13),
 ('33_overlap1','pair_33_overlap1',7,25),
 ('33_overlap2','pair_33_overlap2',7,11),
]

def sha256(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1<<20),b''):h.update(chunk)
    return h.hexdigest()

def verified(path):
    return path.exists() and any(s.strip()=='s VERIFIED' for s in path.read_text().splitlines())


def main():
    revision=(subprocess.check_output(['git','-C',str(BASE/'drat-trim'),'rev-parse','HEAD'],text=True).strip() if (BASE/'drat-trim'/'.git').exists() else (BASE/'checker'/'REVISION.txt').read_text().strip())
    out={'scope':'Necessary critical-pair cases for a lexicographically minimum (member count, support size) Frankl counterexample with M=55,n=13,g=9.',
         'not_a_full_frankl_proof':True,'checker':'drat-trim','checker_revision':revision,
         'source_snapshot':'dual_types_sat_pair_batch2_snapshot.py',
         'source_sha256':sha256(BASE/'dual_types_sat_pair_batch2_snapshot.py'),
         'cases':[]}
    for name,stem,T,R in CASES:
        result_path=BASE/(stem+'.json')
        data=json.loads(result_path.read_text());p=data['parameters']
        assert (p['m'],p['n'],p['g'],p['max_generator_degree'])==(55,13,9,3)
        assert p['critical_pair_types']==[T,R] and not p['fix_degree_three_type']
        assert p['minimum_pair_deletion_cuts'] and p['maximal_filter_cut']
        assert p['minimum_nonempty_member_size_exact'] and not p['generator_redundancy_allowed']
        rec={'case':name,'selected_pair':[T,R],
             'type_sizes':[T.bit_count(),R.bit_count()],
             'intersection_size':(T&R).bit_count(),
             'result_file':result_path.name,'status':data['status'],
             'solver_seconds':data.get('solve_seconds'),
             'wall_deadline_seconds':p['timeout_seconds'],
             'min_critical':p['min_critical'],'min_maximal_types':p.get('min_maximal_types',0),
             'cnf_variables':p['variables'],'cnf_clauses':p['clauses'],
             'cnf_file':stem+'.cnf','cnf_sha256':sha256(BASE/(stem+'.cnf'))}
        if data['status']=='unsat':
            check=BASE/(stem+'_drat_check.log');trimcheck=BASE/(stem+'_trimmed_check.log')
            rec['raw_proof_verified']=verified(check)
            rec['raw_proof_check_log']=check.name
            rec['raw_proof_check_log_sha256']=sha256(check) if check.exists() else None
            trim=BASE/(stem+'_trimmed.drat')
            rec['trimmed_proof_file']=trim.name
            rec['trimmed_proof_verified']=verified(trimcheck)
            if trim.exists():rec['trimmed_proof_sha256']=sha256(trim)
            if trimcheck.exists():
                rec['trimmed_proof_check_log']=trimcheck.name
                rec['trimmed_proof_check_log_sha256']=sha256(trimcheck)
            if rec['raw_proof_verified']:
                data['proof_independently_checked']=True
                data['independent_proof_check']={'checker_revision':revision,'log':check.name,'status':'VERIFIED'}
                result_path.write_text(json.dumps(data,indent=2)+'\n')
        else:
            assert data['status']=='unknown'
            rec['reason_unknown']=data['reason_unknown']
        out['cases'].append(rec)
    out['solver_unsat_cases']=sum(c['status']=='unsat' for c in out['cases'])
    out['independently_verified_unsat_cases']=sum(c.get('raw_proof_verified',False) for c in out['cases'])
    out['unresolved_cases']=[c['case'] for c in out['cases'] if c['status']!='unsat']
    out['all_six_excluded']=not out['unresolved_cases'] and out['independently_verified_unsat_cases']==6
    (BASE/'six_case_manifest.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='cases'},indent=2))
    for c in out['cases']:
        print(c['case'],c['status'],'verified='+str(c.get('raw_proof_verified',False)),
              'trimmed_verified='+str(c.get('trimmed_proof_verified',False)))

if __name__=='__main__':main()
