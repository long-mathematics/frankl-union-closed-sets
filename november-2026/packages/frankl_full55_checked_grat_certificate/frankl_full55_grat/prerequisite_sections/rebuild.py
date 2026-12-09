#!/usr/bin/env python3
"""Reproduce the exact six saved CNFs with the pinned PySAT sequential counters."""
import hashlib,json
from pathlib import Path
from pysat.formula import CNF,IDPool
from pysat.card import CardEnc,EncType
H=Path(__file__).resolve().parent;out=H/'rebuilt';out.mkdir(exist_ok=True);records=[]
for case in json.loads((H/'cases.json').read_text()):
 g=case['indices'];size=1<<g;target=case['members'];pool=IDPool();cnf=CNF()
 types=[T for T in range(1,size) if T.bit_count()<=case['degree']]
 X={T:pool.id() for T in types};Y={U:pool.id() for U in range(size)}
 def card(lits,k,kind,gate=None):
  for cl in getattr(CardEnc,kind)(lits,bound=k,vpool=pool,encoding=EncType.seqcounter).clauses:cnf.append(([-gate] if gate else [])+cl)
 cnf.append([Y[0]]);card(list(Y.values()),target,'equals')
 if case['selected_atmost']:card(list(X.values()),case['selected_atmost'],'atmost')
 for i in range(g):cnf.append([X[T] for T in types if T&(1<<i)])
 for U in range(1,size):
  covers=[]
  for i in range(g):
   if not U&(1<<i):continue
   c=pool.id();covers.append(c);hits=[X[T] for T in types if T&U==T and T&(1<<i)]
   cnf.append([-c]+hits)
   for x in hits:cnf.append([-x,c])
   cnf.append([-Y[U],c])
  cnf.append([Y[U]]+[-c for c in covers])
 for T in types:card([Y[U] for U in range(size) if U&T==T],target-case['frequency_cap'],'atleast',X[T])
 p=out/(case['name']+'.cnf');cnf.to_file(p)
 digest=hashlib.sha256(p.read_bytes()).hexdigest();expected=hashlib.sha256((H/case['cnf']).read_bytes()).hexdigest();assert digest==expected,(case['name'],digest,expected)
 records.append({'name':case['name'],'cnf_sha256':digest,'exact_match':True})
(H/'REBUILD_RESULT.json').write_text(json.dumps(records,indent=2)+'\n');print(json.dumps(records,indent=2))
