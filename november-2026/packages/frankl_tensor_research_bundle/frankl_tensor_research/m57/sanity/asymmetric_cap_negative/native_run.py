#!/usr/bin/env python3
"""Run Kissat on an exact saved CNF, then independently check its conclusion."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
CAMPAIGN = Path(__file__).resolve().parent
def digest(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1048576), b''): h.update(b)
    return h.hexdigest()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--cnf', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--seconds', type=int, required=True)
    ap.add_argument('--parameters', type=Path)
    ap.add_argument('--mapping', type=Path)
    ap.add_argument('--kind', choices=['full55','dual','cnf'], default='full55')
    ap.add_argument('--engine', choices=['kissat','cadical195'], default='kissat')
    ap.add_argument('--seed',type=int,default=0)
    ap.add_argument('--configuration', default='default', choices=['default','unsat','sat','nofactor'])
    a=ap.parse_args()
    a.out=a.out.resolve(); a.out.mkdir(exist_ok=False)
    cnf=a.out/'instance.cnf'; shutil.copyfile(a.cnf,cnf)
    for attr in ['parameters','mapping']:
        p=getattr(a,attr)
        if p: shutil.copyfile(p,a.out/(attr+'.json'))
    shutil.copyfile(__file__,a.out/'native_run.py')
    solver=ROOT/f'work/solvers/{a.engine}/build'/('cadical' if a.engine=='cadical195' else 'kissat')
    if a.engine=='kissat':
        flags=['--default','--factor=false'] if a.configuration=='nofactor' else ['--'+a.configuration]
        cmd=[str(solver),*flags, '--seed='+str(a.seed), '--time='+str(a.seconds),str(cnf),str(a.out/'proof.drat')]
    else:
        cmd=[str(solver),'-t',str(a.seconds),'--seed='+str(a.seed),str(cnf),str(a.out/'proof.drat')]
    record={'command_argv':cmd,'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'cnf_sha256':digest(cnf),'solver_sha256':digest(solver),'source_cnf':str(a.cnf.resolve()),
        'wall_limit_seconds':a.seconds+30,'requested_solver_seconds':a.seconds,
        'solver_git_revision':subprocess.check_output(['git','-C',str(solver.parents[1]),'rev-parse','HEAD'],text=True).strip()}
    (a.out/'command.json').write_text(json.dumps(record,indent=2)+'\n')
    start=time.monotonic()
    timedout=False
    with (a.out/'solver.log').open('w') as log:
        proc=subprocess.Popen(['/usr/bin/time','-v','-o',str(a.out/'resources.log')]+cmd,
            stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
        try:
            rc=proc.wait(timeout=a.seconds+30)
        except subprocess.TimeoutExpired:
            timedout=True
            os.killpg(proc.pid,signal.SIGINT)
            try: proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid,signal.SIGKILL); proc.wait()
            rc=None
    finish(a,rc,start,timedout)

def finish(a,rc,start,timedout):
    cnf=a.out/'instance.cnf'
    text=(a.out/'solver.log').read_text(errors='replace')
    result={'status':'unknown','returncode':rc,'wall_seconds':time.monotonic()-start,
        'external_timeout':timedout,'cnf_sha256':digest(cnf), 'proof_independently_checked':False}
    if rc==20 and '\ns UNSATISFIABLE' in '\n'+text:
        result['status']='unsat'
        (a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n')
        checker=CAMPAIGN/'drat-trim-exitfix'
        checkcmd=[str(checker),str(cnf),str(a.out/'proof.drat'),'-l',str(a.out/'trimmed.drat')]
        result['checker_command_argv']=checkcmd
        with (a.out/'proof_check.log').open('w') as log:
            p=subprocess.run(['/usr/bin/time','-v','-o',str(a.out/'checker_resources.log')]+checkcmd,stdout=log,stderr=subprocess.STDOUT)
        result['checker_returncode']=p.returncode
        checktext=(a.out/'proof_check.log').read_text(errors='replace')
        result['proof_independently_checked']=(p.returncode==0 and 's VERIFIED' in checktext)
        if result['proof_independently_checked']:
            if not (a.out/'trimmed.drat').exists():
                # The checker returns before writing -l output if the CNF
                # is already contradictory under unit propagation. Replay
                # an explicit empty-clause proof separately before accepting it.
                (a.out/'trimmed.drat').write_text('0\n')
                result['trimmed_proof_origin']='Explicit empty clause after raw proof check; independently replayed below.'
            trimmedcmd=[str(checker),str(cnf),str(a.out/'trimmed.drat')]
            with (a.out/'trimmed_check.log').open('w') as log:
                p=subprocess.run(trimmedcmd,stdout=log,stderr=subprocess.STDOUT)
            result['trimmed_proof_independently_checked']=(p.returncode==0 and 's VERIFIED' in (a.out/'trimmed_check.log').read_text())
            result['trimmed_check_command_argv']=trimmedcmd
            result['trimmed_sha256']=digest(a.out/'trimmed.drat')
        else:result['verification_error']='UNSAT proof failed independent checking; no exclusion accepted'
    elif rc==10 and '\ns SATISFIABLE' in '\n'+text:
        result['status']='sat'
        model=[int(v) for line in text.splitlines() if line.startswith('v ') for v in line[2:].split() if v!='0']
        (a.out/'model.txt').write_text('v '+' '.join(map(str,model))+' 0\n')
        values=set(model)
        assert not any(-v in values for v in values)
        clause=[]; checked=0
        with cnf.open() as f:
            for line in f:
                if line.startswith(('c','p')): continue
                for value in map(int,line.split()):
                    if value: clause.append(value)
                    else:
                        assert any(v in values for v in clause)
                        checked+=1; clause=[]
        assert not clause
        result['cnf_clauses_checked']=checked
        if a.kind=='full55':
            p=json.loads((a.out/'parameters.json').read_text())
            names=json.loads((a.out/'mapping.json').read_text())
            def value(lit): return lit if isinstance(lit,bool) else lit in values
            result['parameters']=p
            result['blocks']={b:[sum(1<<i for i,lit in enumerate(row) if value(lit)) for row in rows] for b,rows in names['rows'].items()}
            result['strict_poset_relations']=[list(map(int,ij.split(','))) for ij,v in names['order'].items() if value(v)]
            sys.path.insert(0,str(ROOT/'round4/full55_solver'))
            from verify_blocks import verify
            result['independent_replay']=verify(result)
            family=result['independent_replay']['original_family']
            if p.get('all_avoiding_sections_have_abundant_point'):
                for u in range(p['n']):
                    section=[A for A in family if not(A>>u&1)]
                    assert len(section)<=1 or any(2*sum(A>>v&1 for A in section)>=len(section) for v in range(p['n']) if v!=u)
                result['independent_all_avoiding_sections_checked']=True
            if p.get('ordinary_frequency_order'):
                freq=[sum(bool(A&(1<<i)) for A in family) for i in range(p['ordinary_coordinates'])]
                assert freq==sorted(freq)
                result['independent_frequency_order_checked']=True
            if p.get('minimum_actual_irreducibles'):
                irreducibles=[]
                for A in family:
                    if not A:continue
                    below=0
                    for B in family:
                        if B!=A and B&A==B:below|=B
                    if below!=A:irreducibles.append(A)
                assert len(irreducibles)>=p['minimum_actual_irreducibles']
                result['independent_actual_irreducibles']=irreducibles
                if p.get('minimum_actual_irreducibles_avoiding_each_point'):
                    counts=[sum(not (A>>v&1) for A in irreducibles) for v in range(p['n'])]
                    assert min(counts)>=p['minimum_actual_irreducibles_avoiding_each_point']
                    result['independent_avoiding_irreducible_counts']=counts
            if p.get('common_residual_reducible_or_minimum_irreducibles'):
                A=((1<<p['n'])-1)^result['blocks']['L'][-1];below=0
                for B in family:
                    if B!=A and B&A==B:below|=B
                assert below==A or len(irreducibles)>=p['common_residual_reducible_or_minimum_irreducibles']
                result['independent_common_residual_generator_disjunction_checked']=True
            if p.get('common_residual_large_or_reducible'):
                A=((1<<p['n'])-1)^result['blocks']['L'][-1];below=0
                for B in family:
                    if B!=A and B&A==B:below|=B
                assert A.bit_count()>=6 or below==A
                result['common_residual_size']=A.bit_count();result['common_residual_irreducible']=below!=A
            if p.get('unique_common_residual_member_minimum_size'):
                assert p['n']-result['blocks']['L'][-1].bit_count()>=p['unique_common_residual_member_minimum_size']
            if p.get('isolated_x_avoiding_section'):
                w=p['ordinary_coordinates']
                section=[A for A in family if not A&(1<<w)]
                assert len(section)==28
                assert all(sum(bool(A&(1<<i)) for A in section)<=14 for i in range(p['n']))
                result['independent_avoiding_section_check']=True
                if p.get('isolated_section_minimum_active_points'):
                    union=0
                    for A in section:union|=A
                    assert union.bit_count()>=p['isolated_section_minimum_active_points']
                    result['independent_avoiding_section_active_points']=union.bit_count()
            if p.get('minimum_internal_edges'):
                F=set(family)
                edges=[sum(not A&(1<<i) and A|(1<<i) in F for A in F) for i in range(p['n'])]
                assert min(edges)>=p['minimum_internal_edges']
                result['independent_internal_edge_counts']=edges
            if p.get('full_undominated_frequency_band'):
                columns=[{A for A in family if A&(1<<i)} for i in range(p['n'])]
                for i,col in enumerate(columns):
                    dominated=any(i!=j and col<other for j,other in enumerate(columns))
                    assert len(col)<=24 if dominated else 25<=len(col)<=27
                result['independent_full_undominated_band_checked']=True
        elif a.kind=='dual':
            p=json.loads((a.out/'parameters.json').read_text());names=json.loads((a.out/'mapping.json').read_text())
            result['parameters']=p
            result['selected_types']=sorted(int(T) for T,v in names['types'].items() if v in values)
            result['dual_members']=sorted(int(U) for U,v in names['unions'].items() if v in values)
            sys.path.insert(0,str(ROOT/'round4/compact_solver'))
            from verify_dual_model import verify
            result['independent_replay']=verify(result)
            if p.get('omitted_dual_supersets'):
                T,R=p['critical_pair_types'];S=T|R
                assert all((U in result['dual_members'])==(U not in p['omitted_dual_supersets']) for U in range(1<<p['g']) if U&S==S)
            if p.get('shared_generator_minimum_size'):
                T,R=p['critical_pair_types'];shared=T&R
                assert shared.bit_count()==1
                assert sum(bool(H&shared) for H in result['selected_types'])>=p['shared_generator_minimum_size']
            if p.get('all_generators_exact_size'):
                assert all(sum(bool(H&(1<<i)) for H in result['selected_types'])==p['all_generators_exact_size'] for i in range(p['g']))
            if p.get('higher_irreducible_deletions'):
                import itertools
                types=result['selected_types'];D=result['dual_members'];g=p['g'];m=p['m']
                degrees=[m-sum(T&U==T for U in D) for T in types];checked=0
                for size in p['higher_irreducible_deletions']:
                    for indices in itertools.combinations(range(g),size):
                        K=sum(1<<i for i in indices)
                        assert any(d-(T&K).bit_count()>=(m-size+1)//2 for T,d in zip(types,degrees));checked+=1
                result['independent_higher_deletion_subsets_checked']=checked
            if p.get('maximal8_case'):
                case=p['maximal8_case'];chosen=result['selected_types']
                assert {T for T in chosen if T.bit_count()==1}==set(case['singles'])
                assert {T for T in chosen if T.bit_count()==2}==set(case['pairs'])
                maximal=[T for T in chosen if not any(T!=R and T&R==T for R in chosen)]
                assert len(maximal)==8 and {T for T in maximal if T.bit_count()==2}==set(case['maximal_pairs'])
                result['independent_maximal8_orbit_checked']=True
            if p.get('small_type_catalog_case'):
                case=p['small_type_catalog_case'];chosen=result['selected_types']
                assert {T for T in chosen if T.bit_count()==1}==set(case['singletons'])
                assert {T for T in chosen if T.bit_count()==2}==set(case['pairs'])
                result['independent_small_type_orbit_checked']=True
            (a.out/'decoded_model.json').write_text(json.dumps(result,indent=2)+'\n')
    elif rc not in [0,None]:
        result['status']='error'
    proof=a.out/'proof.drat'
    if proof.exists():
        result['proof_sha256']=digest(proof)
        result['proof_bytes']=proof.stat().st_size
        result['proof_complete']=result['status']=='unsat'
    (a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__': main()
