#!/usr/bin/env python3
"""Exact unions of singleton/pair generators on six indices, with filter bounds."""
import argparse,json,shutil,subprocess,sys
from pathlib import Path
from pysat.formula import CNF,IDPool
from pysat.card import CardEnc,EncType
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--members',type=int,required=True);ap.add_argument('--indices',type=int,default=6);ap.add_argument('--degree',type=int,default=2);ap.add_argument('--selected-atmost',type=int);a=ap.parse_args();target=a.members;g=a.indices;size=1<<g
pool=IDPool();cnf=CNF();types=[T for T in range(1,size) if T.bit_count()<=a.degree]
X={T:pool.id() for T in types};Y={U:pool.id() for U in range(size)}
def card(v,k,kind,gate=None):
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
for T in types:card([Y[U] for U in range(size) if U&T==T],target-15,'atleast',X[T])
name=f'section_g{g}_d{a.degree}_m{target}'
model=H/(name+'_model');out=H/name;model.mkdir(exist_ok=False)
cnf.to_file(model/'instance.cnf');shutil.copyfile(__file__,model/'source.py')
(model/'mapping.json').write_text(json.dumps({'types':X,'members':Y},indent=2)+'\n')
(model/'scope.json').write_text(json.dumps({'indices':g,'members':target,'type_size_atmost':a.degree,'selected_atmost':a.selected_atmost,'minimum_filter':target-15,'argv':sys.argv,'variables':cnf.nv,'clauses':len(cnf.clauses)},indent=2)+'\n')
subprocess.run([sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--out',str(out),'--kind','cnf','--engine','cadical195','--seconds','300'],check=True)
r=json.loads((out/'result.json').read_text())
if r['status']=='sat':
 pos={int(v) for v in (out/'model.txt').read_text().split() if v not in ['v','0'] and int(v)>0};selected=[T for T,v in X.items() if v in pos];D={0}
 for T in selected:D|={U|T for U in tuple(D)}
 assert not a.selected_atmost or len(selected)<=a.selected_atmost
 assert len(D)==target and size-1 in D and D=={U for U,v in Y.items() if v in pos}
 assert all(U|V in D for U in D for V in D)
 assert all(sum(U&T==T for U in D)>=target-15 for T in selected)
 F={sum(1<<j for j,T in enumerate(selected) if U&T!=T) for U in D};freq=[sum(bool(A&(1<<j)) for A in F) for j in range(len(selected))]
 assert len(F)==target and all(A|B in F for A in F for B in F) and max(freq)<=15
 (out/'family_replay.json').write_text(json.dumps({'selected':selected,'D':sorted(D),'original_family':sorted(F),'frequencies':freq,'all_ordered_unions_checked':len(F)**2,'all_coordinates_strictly_rare':max(freq)*2<len(F)},indent=2)+'\n')
