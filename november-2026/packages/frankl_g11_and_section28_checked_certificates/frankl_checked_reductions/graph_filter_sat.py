#!/usr/bin/env python3
"""Exact unions of singleton/pair generators on six indices, with filter bounds."""
import argparse,json,shutil,subprocess,sys
from pathlib import Path
from pysat.formula import CNF,IDPool
from pysat.card import CardEnc,EncType
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--members',type=int,required=True);ap.add_argument('--indices',type=int,default=6);ap.add_argument('--degree',type=int,default=2);ap.add_argument('--selected-atmost',type=int);ap.add_argument('--cap',type=int,default=15);ap.add_argument('--encoding',choices=['sequential','binary'],default='sequential');ap.add_argument('--seconds',type=int,default=300);ap.add_argument('--exact-generators',action='store_true');a=ap.parse_args();target=a.members;g=a.indices;size=1<<g
pool=IDPool();cnf=CNF();types=[T for T in range(1,size) if T.bit_count()<=a.degree]
X={T:pool.id() for T in types};Y={U:pool.id() for U in range(size)}
from binary_cardinality import BinaryCardinality
binary=BinaryCardinality(pool,cnf)
def card(v,k,kind,gate=None):
 if a.encoding=='binary':binary.add(v,k,kind,gate);return
 for cl in getattr(CardEnc,kind)(v,bound=k,vpool=pool,encoding=EncType.seqcounter).clauses:cnf.append(([-gate] if gate else [])+cl)
cnf.append([Y[0]]);card(list(Y.values()),target,'equals')
if a.selected_atmost:card(list(X.values()),a.selected_atmost,'atmost')
for i in range(g):cnf.append([X[T] for T in types if T&(1<<i)])
for U in range(1,size):
 covered=[]
 for i in range(g):
  if not U&(1<<i):continue
  c=pool.id();covered.append(c);hits=[X[T] for T in types if T&U==T and T&(1<<i)]
  cnf.append([-c]+hits)
  for x in hits:cnf.append([-x,c])
  cnf.append([-Y[U],c])
 cnf.append([Y[U]]+[-c for c in covered])
for T in types:card([Y[U] for U in range(size) if U&T==T],target-a.cap,'atleast',X[T])
if a.exact_generators:
 differences={}
 for j in range(g):
  for i in range(g):
   if i==j:continue
   d=pool.id();differences[j,i]=d;hits=[X[T] for T in types if T&(1<<j) and not T&(1<<i)]
   cnf.append([-d]+hits)
   for x in hits:cnf.append([-x,d])
 for i in range(g):
  ws=[]
  for T in types:
   if not T&(1<<i):continue
   w=pool.id();ws.append(w);cnf.append([-w,X[T]])
   for j in range(g):
    if j!=i and T&(1<<j):cnf.append([-w,differences[j,i]])
  cnf.append(ws)
name=f'section_g{g}_d{a.degree}_m{target}'+(f'_cap{a.cap}' if a.cap!=15 else '')+('_binary' if a.encoding=='binary' else '')+('_exact' if a.exact_generators else '')
model=H/(name+'_model');out=H/name;model.mkdir(exist_ok=False)
cnf.to_file(model/'instance.cnf');shutil.copyfile(__file__,model/'source.py');shutil.copyfile(H/'binary_cardinality.py',model/'binary_cardinality.py')
(model/'mapping.json').write_text(json.dumps({'types':X,'members':Y},indent=2)+'\n')
(model/'scope.json').write_text(json.dumps({'indices':g,'members':target,'type_size_atmost':a.degree,'selected_atmost':a.selected_atmost,'minimum_filter':target-a.cap,'argv':sys.argv,'encoding':a.encoding,'exact_generators':a.exact_generators,'variables':cnf.nv,'clauses':len(cnf.clauses)},indent=2)+'\n')
subprocess.run([sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--out',str(out),'--kind','cnf','--engine','cadical195','--seconds',str(a.seconds)],check=True)
r=json.loads((out/'result.json').read_text())
if r['status']=='sat':
 pos={int(v) for v in (out/'model.txt').read_text().split() if v not in ['v','0'] and int(v)>0};selected=[T for T,v in X.items() if v in pos];D={0}
 for T in selected:D|={U|T for U in tuple(D)}
 assert not a.selected_atmost or len(selected)<=a.selected_atmost
 assert len(D)==target and size-1 in D and D=={U for U,v in Y.items() if v in pos}
 assert all(U|V in D for U in D for V in D)
 assert all(sum(U&T==T for U in D)>=target-a.cap for T in selected)
 F={sum(1<<j for j,T in enumerate(selected) if U&T!=T) for U in D};freq=[sum(bool(A&(1<<j)) for A in F) for j in range(len(selected))]
 assert len(F)==target and all(A|B in F for A in F for B in F) and max(freq)<=a.cap
 if a.exact_generators:
  irreducible=[]
  for A in F-{0}:
   below=0
   for B in F:
    if B!=A and B&A==B:below|=B
   if below!=A:irreducible.append(A)
  generators=[sum(1<<j for j,T in enumerate(selected) if T&(1<<i)) for i in range(g)]
  assert len(set(generators))==g and set(generators)==set(irreducible)
 (out/'family_replay.json').write_text(json.dumps({'selected':selected,'D':sorted(D),'original_family':sorted(F),'frequencies':freq,'all_ordered_unions_checked':len(F)**2,'all_coordinates_strictly_rare':max(freq)*2<len(F)},indent=2)+'\n')
