#!/usr/bin/env python3
"""Replay the finite checks in this archive; never claims to prove Frankl."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parent
manifest=json.loads((ROOT/'MANIFEST.json').read_text())
for name,digest in manifest.items():
    assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name

def call(cmd):
    p=subprocess.run(cmd,check=True,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    return p.stdout

with tempfile.TemporaryDirectory(prefix='frankl_tensor_replay_') as td:
    tmp=Path(td)
    shutil.copyfile(ROOT/'tensor/check_bridge.py',tmp/'check_bridge.py')
    identities=json.loads(call([sys.executable,str(tmp/'check_bridge.py')]))
    assert identities['all_checks_passed'] and identities['families']==2480
    cpp=tmp/'enumerate'
    call(['g++','-O3','-std=c++17',str(ROOT/'tensor/enumerate_retraction.cpp'),'-o',str(cpp)])
    n4=json.loads(call([str(cpp),'4',str(tmp/'families4.txt')]))
    n5=json.loads(call([str(cpp),'5']))
    assert not n4['counterexample'] and n4['families']==2480
    assert not n5['counterexample'] and n5['families']==1385552
    actual=list(map(int,(tmp/'families4.txt').read_text().split()))
    expected=set()
    for mask in range(1,1<<16,2):
        F=[A for A in range(16) if mask>>A&1]
        if all(mask>>(A|B)&1 for A in F for B in F):expected.add(mask)
    assert len(actual)==len(set(actual)) and set(actual)==expected
    checker=tmp/'drat-trim'
    call(['cc','-O2','-std=c99','-D_GNU_SOURCE',str(ROOT/'checker/drat-trim.c'),'-o',str(checker)])
    for case in ['asymmetric_cap_negative','asymmetric_closure_negative']:
        folder=ROOT/'m57/sanity'/case
        for proof in ['proof.drat','trimmed.drat']:
            result=call([str(checker),str(folder/'instance.cnf'),str(folder/proof)])
            assert 's VERIFIED' in result
    positive=json.loads((ROOT/'m57/sanity/asymmetric_positive/result.json').read_text())
    F=positive['independent_replay']['original_family'];n=positive['parameters']['n']
    assert len(F)==len(set(F)) and all(A|B in F for A in F for B in F)
    for A in F:
        ideal=[B for B in F if A&B==B]
        assert len(ideal)<=1 or len(ideal)==len(F) or any(2*sum(B>>i&1 for B in ideal)>=len(ideal) for i in range(n))
    search=json.loads((ROOT/'m57/search/result.json').read_text())
    assert search['status']=='unknown' and not search['proof_complete']
    report={'finite_checks_passed':True,'n4_families':n4['families'],
            'n5_families':n5['families'],'negative_sanity_proofs_replayed':4,
            'M57_status':'UNKNOWN','frankl_resolved':False}
    print(json.dumps(report,indent=2))
