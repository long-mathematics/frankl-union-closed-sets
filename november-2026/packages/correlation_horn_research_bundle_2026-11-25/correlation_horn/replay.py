#!/usr/bin/env python3
"""Portable replay of the correlation/Horn checkpoint.

Requires Python 3, a C compiler, and a C++17 compiler. python-sat 1.9.dev25
is optional for rebuilding the CNF and the exhaustive encoding audits.
No network access or original handoff directory is needed.
"""
import hashlib,importlib.util,json,subprocess,sys,tempfile
from pathlib import Path
H=Path(__file__).resolve().parent
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def run(args):
    p=subprocess.run([str(a) for a in args],cwd=H,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if p.returncode:raise RuntimeError({'command':list(map(str,args)),'returncode':p.returncode,'stdout':p.stdout[-2000:],'stderr':p.stderr[-2000:]})
    return p.stdout
def same(actual,path):
    assert json.loads(actual)==json.loads((H/path).read_text()),path

manifest=json.loads((H/'MANIFEST.json').read_text())
for path,sha in manifest.items():assert digest(H/path)==sha,path
results={'manifest_files_checked':len(manifest)}
with tempfile.TemporaryDirectory(prefix='replay-',dir=H) as td:
    T=Path(td)
    run(['c++','-O3','-std=c++17',H/'census.cpp','-o',T/'census'])
    same(run([T/'census',4]),'census_n4.json');same(run([T/'census',5]),'census_n5.json')
    results['family_censuses']='passed'
    run([sys.executable,H/'verify.py']);results['independent_four_label_census']='passed'
    run(['c++','-O3','-std=c++17',H/'horn_exhaustive.cpp','-o',T/'horn'])
    same(run([T/'horn',6,T/'horn_families.txt']),'horn_n6.json')
    assert digest(T/'horn_families.txt')==digest(H/'horn_n6_families.txt')
    run([sys.executable,H/'verify.py','--horn',6]);results['independent_horn_coverage']='passed'
    run(['c++','-O3','-std=c++17',H/'verify_horn_families.cpp','-o',T/'check_horn'])
    same(run([T/'check_horn',H/'horn_n6_families.txt']),'horn_family_direct_verification.json')
    results['all_horn_families_directly_checked']='passed'
    run(['c++','-O3','-std=c++17',H/'horn_sample.cpp','-o',T/'sample'])
    same(run([T/'sample',15000]),'horn_sample_90000_final.json')
    results['seeded_90000_presentation_replay']='passed'
    run([sys.executable,H/'verify_benchmark.py']);run([sys.executable,H/'verify_uniformity.py'])
    results['benchmark_and_uniformity']='passed'
    run(['cc','-O2',H/'checker/drat-trim.c','-o',T/'checker'])
    out=run([T/'checker',H/'certificate_n6/instance.cnf',H/'certificate_n6/trimmed.drat'])
    assert 's VERIFIED' in out;results['six_label_drat_certificate']='verified'
    if importlib.util.find_spec('pysat'):
        run([sys.executable,H/'build_escape_sat.py',6,T/'rebuilt_n6'])
        assert digest(T/'rebuilt_n6/instance.cnf')==digest(H/'certificate_n6/instance.cnf')
        run([sys.executable,H/'verify_encoding.py'])
        run([sys.executable,H/'verify_encoding.py','--ordered'])
        results['cnf_rebuild_and_encoding_audits']='passed'
    else:results['cnf_rebuild_and_encoding_audits']='not run: optional python-sat is unavailable'
results.update(passed=True,frankl_resolved=False,seven_label_escape_status='UNKNOWN; timeout excludes nothing')
print(json.dumps(results,indent=2))
