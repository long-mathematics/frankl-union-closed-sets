#!/usr/bin/env python3
"""Hash-check six saved CNFs, then independently replay the four trimmed proofs."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

BASE=Path(__file__).resolve().parent

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda:stream.read(1<<20),b''):h.update(chunk)
    return h.hexdigest()


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--checker',default=str(BASE/'checker'/'drat-trim'))
    parser.add_argument('--hash-only',action='store_true')
    parser.add_argument('--timeout',type=int,default=120)
    args=parser.parse_args()
    manifest=json.loads((BASE/'six_case_manifest.json').read_text())
    assert digest(BASE/manifest['source_snapshot'])==manifest['source_sha256'],'source hash mismatch'
    for case in manifest['cases']:
        assert digest(BASE/case['cnf_file'])==case['cnf_sha256'],case['case']+': CNF hash mismatch'
        if case['status']=='unsat':
            assert case['raw_proof_verified'] and case['trimmed_proof_verified']
            assert digest(BASE/case['trimmed_proof_file'])==case['trimmed_proof_sha256'],case['case']+': proof hash mismatch'
    print('All six CNF hashes, source hash and four proof hashes match.',flush=True)
    if args.hash_only:return
    checker=Path(args.checker).resolve()
    if not checker.is_file():
        raise SystemExit('Build the checker first; see PORTABLE_CERTIFICATES.md, or pass --checker /path/to/drat-trim.')
    for case in manifest['cases']:
        if case['status']!='unsat':
            print(case['case']+': UNKNOWN; no exclusion claimed.',flush=True)
            continue
        run=subprocess.run([str(checker),str(BASE/case['cnf_file']),str(BASE/case['trimmed_proof_file']),'-t',str(args.timeout)],
                           text=True,capture_output=True,timeout=args.timeout+10)
        verified=run.returncode==0 and any(line.strip()=='s VERIFIED' for line in run.stdout.splitlines())
        if not verified:
            print(run.stdout);print(run.stderr)
            raise SystemExit(case['case']+': proof check did not verify.')
        print(case['case']+': independently VERIFIED.',flush=True)
    print('Four classes verified; the two 2,2 classes remain unresolved.',flush=True)

if __name__=='__main__':main()
