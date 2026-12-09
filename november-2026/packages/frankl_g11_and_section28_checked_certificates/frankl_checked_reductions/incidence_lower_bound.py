#!/usr/bin/env python3
"""Test a stronger incidence-only invariant, dropping all rarity constraints."""
import argparse,hashlib,json,shutil,subprocess,sys
from pathlib import Path
from pysat.formula import CNF,IDPool
from binary_cardinality import BinaryCardinality
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--seconds',type=int,default=600);ap.add_argument('--bound',type=int,default=55);ap.add_argument('--g',type=int,default=11);ap.add_argument('--n',type=int,default=13);ap.add_argument('--min-size',type=int,default=3);ap.add_argument('--anchor-triple',action='store_true');ap.add_argument('--ordered',action='store_true');a=ap.parse_args()
g=a.g;n=a.n;pool=IDPool();cnf=CNF();b=BinaryCardinality(pool,cnf)
types=[T for T in range(1,1<<g) if T.bit_count()<=3];X={T:pool.id() for T in types};Y={U:pool.id() for U in range(1<<g)}
b.add(list(X.values()),n,'equals');b.add(list(Y.values()),a.bound,'atmost');cnf.append([Y[0]])
for i in range(g):b.add([x for T,x in X.items() if T&(1<<i)],a.min_size,'atleast')
for T in types:
 ws=[]
 for i in range(g):
  if not T&(1<<i):continue
  w=pool.id();ws.append(w)
  for R in types:
   if R!=T and R&T==R and R&(1<<i):cnf.append([-w,-X[R]])
 cnf.append([-X[T],*ws])
for U in range(1,1<<g):
 cover=[]
 for i in range(g):
  if not U&(1<<i):continue
  c=pool.id();cover.append(c);hits=[x for T,x in X.items() if T&U==T and T&(1<<i)]
  cnf.append([-c,*hits])
  for x in hits:cnf.append([-x,c])
  cnf.append([-Y[U],c])
 cnf.append([Y[U],*[-c for c in cover]])
# Distinct actual irreducibles are required, not a redundant generator list.
differences={}
for i in range(g):
 for j in range(g):
  if i==j:continue
  z=pool.id();differences[j,i]=z;hits=[x for T,x in X.items() if T&(1<<j) and not T&(1<<i)]
  cnf.append([-z,*hits])
  for x in hits:cnf.append([-x,z])
for i in range(g):
 ws=[]
 for T,x in X.items():
  if not T&(1<<i):continue
  w=pool.id();ws.append(w);cnf.append([-w,x])
  for j in range(g):
   if i!=j and T&(1<<j):cnf.append([-w,differences[j,i]])
 cnf.append(ws)
if a.anchor_triple:
 assert g>=3 and g*a.min_size>2*n,'Triple existence must follow from incidence counting.'
 cnf.append([X[7]])
if a.ordered:
 from frequency_order import count_bits,greater_equal
 groups=[list(range(3)),list(range(3,g))] if a.anchor_triple else [list(range(g))]
 sums=[count_bits(b,[x for T,x in X.items() if T&(1<<i)],len(types).bit_length()) for i in range(g)]
 for group in groups:
  for i,j in zip(group,group[1:]):greater_equal(b,sums[j],sums[i])
name=f'incidence_g{g}_n{n}_bound{a.bound}'+('_anchor' if a.anchor_triple else '')+('_ordered' if a.ordered else '');model=H/(name+'_model');out=H/name;model.mkdir(exist_ok=False);cnf.to_file(model/'instance.cnf')
p={'g':g,'n':n,'union_count_atmost':a.bound,'maximum_point_type_size':3,'minimum_generator_size':a.min_size,'essential_point_types':True,'actual_generators_required':True,'frequency_constraints':False,'anchor_triple':a.anchor_triple,'generator_size_order_groups':groups if a.ordered else None,'variables':cnf.nv,'clauses':len(cnf.clauses)}
for file,data in [('parameters.json',p),('mapping.json',{'types':X,'members':Y}),('build_command.json',{'argv':sys.argv,'cnf_sha256':hashlib.sha256((model/'instance.cnf').read_bytes()).hexdigest()})]:(model/file).write_text(json.dumps(data,indent=2)+'\n')
for f in ['incidence_lower_bound.py','binary_cardinality.py','frequency_order.py']:shutil.copyfile(H/f,model/f)
subprocess.run([sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--parameters',str(model/'parameters.json'),'--mapping',str(model/'mapping.json'),'--kind','cnf','--out',str(out),'--engine','kissat','--seconds',str(a.seconds)],check=True)
r=json.loads((out/'result.json').read_text())
if r['status']=='sat':
 vals={int(x) for x in (out/'model.txt').read_text().split() if x not in ['v','0']};chosen=[T for T,x in X.items() if x in vals];assert len(chosen)==n
 D={0}
 for T in chosen:D|={U|T for U in tuple(D)}
 assert D=={U for U,y in Y.items() if y in vals} and len(D)<=a.bound
 for T in chosen:
  below=0
  for R in chosen:
   if R!=T and R&T==R:below|=R
  assert below!=T
 gs=[sum(1<<j for j,T in enumerate(chosen) if T&(1<<i)) for i in range(g)];assert len(set(gs))==g and min(G.bit_count() for G in gs)>=a.min_size
 F={0}
 for G in gs:F|={A|G for A in tuple(F)}
 assert len(F)==len(D) and all(A|B in F for A in F for B in F)
 irreducibles=[]
 for A in F-{0}:
  below=0
  for B in F:
   if B!=A and B&A==B:below|=B
  if below!=A:irreducibles.append(A)
 assert set(irreducibles)==set(gs)
 if a.anchor_triple:assert 7 in chosen
 if a.ordered:
  for group in groups:assert [gs[i].bit_count() for i in group]==sorted(gs[i].bit_count() for i in group)
 freq=[sum(bool(A&(1<<j)) for A in F) for j in range(n)]
 replay={'verified':True,'point_types':chosen,'generators':gs,'family':sorted(F),'frequencies':freq,'members':len(F),'all_ordered_unions_checked':len(F)**2,'genuine_counterexample':2*max(freq)<len(F),'scope':'Incidence-only invariant probe; rarity was deliberately not imposed.'}
 (out/'independent_family_replay.json').write_text(json.dumps(replay,indent=2)+'\n');r['independent_family_replay_checked']=True;(out/'result.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r,indent=2))
