#!/usr/bin/env python3
"""Verify all six exact CNFs and DRAT proofs; only Python stdlib and C compiler needed."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

BASE=Path(__file__).resolve().parent
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--hash-only',action='store_true')
    ap.add_argument('--timeout',type=int,default=600);args=ap.parse_args()
    m=json.loads((BASE/'manifest.json').read_text())
    assert m['all_six_excluded'] and len(m['cases'])==6
    assert sha(BASE/'encoder.py')==m['source_sha256']
    assert sha(BASE/'checker/drat-trim.c')==m['checker_source_sha256']
    for c in m['cases']:
        assert c['status']=='unsat'
        assert sha(BASE/c['cnf_file'])==c['cnf_sha256']
        assert sha(BASE/c['proof_file'])==c['proof_sha256']
    print('All six CNF/proof hashes and encoder/checker hashes match.',flush=True)
    if args.hash_only:return
    checker=BASE/'checker/drat-trim'
    build=['cc',str(BASE/'checker/drat-trim.c'),'-std=c99','-D_GNU_SOURCE','-O2','-o',str(checker)]
    subprocess.run(build,check=True)
    results=[]
    for c in m['cases']:
        cmd=[str(checker),str(BASE/c['cnf_file']),str(BASE/c['proof_file']),'-t',str(args.timeout)]
        cp=subprocess.run(cmd,text=True,capture_output=True,timeout=args.timeout+20)
        (BASE/c['case']/'portable_replay.log').write_text(cp.stdout+cp.stderr)
        verified=cp.returncode==0 and any(line.strip()=='s VERIFIED' for line in cp.stdout.splitlines())
        results.append({'case':c['case'],'verified':verified,'command_argv':cmd})
        print(c['case']+': '+('VERIFIED' if verified else 'FAILED'),flush=True)
        assert verified
    (BASE/'REPLAY_RESULT.json').write_text(json.dumps({'all_six_verified':True,'compile_command':build,'cases':results},indent=2)+'\n')
    print('All six g9 critical-pair cases independently VERIFIED. Full55 and Frankl remain unresolved.',flush=True)
if __name__=='__main__':main()
