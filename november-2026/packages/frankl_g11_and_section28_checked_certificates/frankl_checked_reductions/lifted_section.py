#!/usr/bin/env python3
"""Necessary g11 section with all13 original point types retained."""
import argparse,hashlib,json,shutil,sys
from pathlib import Path
from pysat.formula import CNF,IDPool
from binary_cardinality import BinaryCardinality
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--h',type=int,choices=[2,3],required=True);ap.add_argument('--sanity',choices=['positive','negative']);ap.add_argument('--out',type=Path,required=True);a=ap.parse_args()
g=5 if a.sanity else 11;n=10 if a.sanity else 13
if a.sanity:assert a.h==2
members=(8 if a.sanity=='positive' else 7) if a.sanity else 28;cap=6 if a.sanity else 14
T=(1<<a.h)-1;q=g-a.h;pool=IDPool();cnf=CNF();b=BinaryCardinality(pool,cnf)
types=[R for R in range(1,1<<g) if R.bit_count()<=3];X={R:pool.id() for R in types};cnf.append([X[T]]);b.add(list(X.values()),n,'equals')
if a.sanity:
 for R,x in X.items():cnf.append([x if R.bit_count()==2 else -x])
for R in types:
 if R!=T and R&T==T:cnf.append([-X[R]]) # The distinguished critical point is maximal.
 witnesses=[]
 for i in range(g):
  if not R&(1<<i):continue
  w=pool.id();witnesses.append(w)
  for S in types:
   if S!=R and S&R==S and S&(1<<i):cnf.append([-w,-X[S]])
 cnf.append([-X[R],*witnesses])
for i in range(g):b.add([x for R,x in X.items() if R&(1<<i)],3,'atleast')
# Every original generator is a distinct actual irreducible.
different={}
for j in range(g):
 for i in range(g):
  if i==j:continue
  w=pool.id();different[j,i]=w;hits=[x for R,x in X.items() if R&(1<<j) and not R&(1<<i)]
  cnf.append([-w,*hits])
  for x in hits:cnf.append([-x,w])
for i in range(g):
 ws=[]
 for R,x in X.items():
  if not R&(1<<i):continue
  w=pool.id();ws.append(w);cnf.append([-w,x])
  for j in range(g):
   if i!=j and R&(1<<j):cnf.append([-w,different[j,i]])
 cnf.append(ws)
projections=sorted({R>>a.h for R in types if R>>a.h});Z={P:pool.id() for P in projections}
for P,z in Z.items():
 hits=[x for R,x in X.items() if R>>a.h==P];cnf.append([-z,*hits])
 for x in hits:cnf.append([-x,z])
Y={U:pool.id() for U in range(1<<q)};cnf.append([Y[0]]);b.add(list(Y.values()),members,'equals')
for U in range(1,1<<q):
 covered=[]
 for i in range(q):
  if not U&(1<<i):continue
  c=pool.id();covered.append(c);hits=[z for P,z in Z.items() if P&U==P and P&(1<<i)]
  cnf.append([-c,*hits])
  for z in hits:cnf.append([-z,c])
  cnf.append([-Y[U],c])
 cnf.append([Y[U],*[-c for c in covered]])
for P,z in Z.items():b.add([y for U,y in Y.items() if P&U==P],members-cap,'atleast',gate=z)
# Among selected original types, empty projections are zero section columns.
# Keep actual point multiplicities; no quotient minimum-size assumption is used.
p={'scope':'Sanity family' if a.sanity else 'Necessary original-type lift of isolated28-member section, not full55 model','g':g,'n':n,'isolated_type':T,'isolated_type_size':a.h,'section_generators':q,'section_members':members,'section_frequency_cap':cap,'point_type_size_cap':3,'minimum_original_generator_size':3,'original_member_count_unconstrained':True,'variables':cnf.nv,'clauses':len(cnf.clauses)}
a.out.mkdir(exist_ok=False);cnf.to_file(a.out/'instance.cnf')
for name,data in [('parameters.json',p),('mapping.json',{'original_types':X,'projected_types':Z,'section_unions':Y}),('build_command.json',{'argv':sys.argv,'cnf_sha256':hashlib.sha256((a.out/'instance.cnf').read_bytes()).hexdigest()})]:(a.out/name).write_text(json.dumps(data,indent=2)+'\n')
for name in ['lifted_section.py','binary_cardinality.py']:shutil.copyfile(H/name,a.out/name)
print(json.dumps(p,indent=2))
