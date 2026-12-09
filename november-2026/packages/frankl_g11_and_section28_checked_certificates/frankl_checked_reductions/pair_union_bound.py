#!/usr/bin/env python3
"""Incidence-only lower bound from unions of at most two actual generators."""
import argparse,hashlib,itertools,json,shutil,subprocess,sys
from pathlib import Path
from pysat.formula import CNF,IDPool
from binary_cardinality import BinaryCardinality
H=Path(__file__).resolve().parent
def build(g,n,bound,pin=None):
 pool=IDPool();cnf=CNF();b=BinaryCardinality(pool,cnf)
 types=[T for T in range(1,1<<g) if T.bit_count()<=3];X={T:pool.id() for T in types}
 b.add(list(X.values()),n,'equals')
 for i in range(g):b.add([x for T,x in X.items() if T>>i&1],3,'atleast')
 for T,x in X.items():
  ws=[]
  for i in range(g):
   if not T>>i&1:continue
   w=pool.id();ws.append(w)
   for R,y in X.items():
    if R!=T and R&T==R and R>>i&1:cnf.append([-w,-y])
  cnf.append([-x,*ws])
 diffs={}
 for j in range(g):
  for i in range(g):
   if i==j:continue
   d=pool.id();diffs[j,i]=d;hits=[x for T,x in X.items() if T>>j&1 and not T>>i&1]
   cnf.append([-d,*hits])
   for x in hits:cnf.append([-x,d])
 for i in range(g):
  ws=[]
  for T,x in X.items():
   if not T>>i&1:continue
   w=pool.id();ws.append(w);cnf.append([-w,x])
   for j in range(g):
    if j!=i and T>>j&1:cnf.append([-w,diffs[j,i]])
  cnf.append(ws)
 subsets=[0]+[1<<i for i in range(g)]+[(1<<i)|(1<<j) for i,j in itertools.combinations(range(g),2)]
 reps=[]
 for k,A in enumerate(subsets):
  equal=[]
  for B in subsets[:k]:
   e=pool.id();equal.append(e);distinguish=[x for T,x in X.items() if bool(T&A)!=bool(T&B)]
   for x in distinguish:cnf.append([-e,-x])
   cnf.append([e,*distinguish])
  r=pool.id();reps.append(r)
  for e in equal:cnf.append([-r,-e])
  cnf.append([r,*equal])
 b.add(reps,bound,'atmost')
 if pin is not None:
  for T,x in X.items():cnf.append([x if T in pin else -x])
 p={'g':g,'n':n,'minimum_generator_size':3,'maximum_point_type_size':3,'essential_point_types':True,'actual_generators_required':True,'frequency_constraints':False,'two_generator_union_count_atmost':bound,'pin':pin,'variables':cnf.nv,'clauses':len(cnf.clauses)}
 return cnf,p,{'types':X,'generator_subsets':subsets,'representatives':reps}
def replay(folder,mapping,p):
 vals={int(x) for x in (folder/'model.txt').read_text().split() if x not in ['v','0']}
 types=[int(T) for T,x in mapping['types'].items() if x in vals];g=p['g'];n=p['n'];assert len(types)==n
 for T in types:
  below=0
  for R in types:
   if R!=T and R&T==R:below|=R
  assert below!=T
 gs=[sum(1<<j for j,T in enumerate(types) if T>>i&1) for i in range(g)]
 assert len(set(gs))==g and min(G.bit_count() for G in gs)>=3
 for G in gs:
  below=0
  for R in gs:
   if R!=G and R&G==R:below|=R
  assert below!=G
 seen=set();flags=[]
 for S in mapping['generator_subsets']:
  A=0
  for i,G in enumerate(gs):
   if S>>i&1:A|=G
  flags.append(A not in seen);seen.add(A)
 assert flags==[r in vals for r in mapping['representatives']]
 assert len(seen)<=p['two_generator_union_count_atmost']
 F={0}
 for G in gs:F.update(A|G for A in tuple(F))
 assert all(A|B in F for A in F for B in F)
 freq=[sum(A>>i&1 for A in F) for i in range(n)]
 report={'verified':True,'types':types,'generators':gs,'family':sorted(F),'frequencies':freq,'members':len(F),'members_from_at_most_two_generators':len(seen),'all_ordered_unions_checked':len(F)**2,'genuine_counterexample':2*max(freq)<len(F),'scope':'Incidence-only pair-union invariant probe; full family count and rarity were not imposed.'}
 (folder/'independent_family_replay.json').write_text(json.dumps(report,indent=2)+'\n');return report
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--g',type=int,default=11);ap.add_argument('--n',type=int,default=13);ap.add_argument('--bound',type=int,default=55);ap.add_argument('--seconds',type=int,default=600);ap.add_argument('--pin',type=str);a=ap.parse_args()
 pin=json.loads(a.pin) if a.pin else None;cnf,p,mapping=build(a.g,a.n,a.bound,pin)
 name=f'pair_union_g{a.g}_n{a.n}_bound{a.bound}';model=H/(name+'_model');out=H/name;model.mkdir(exist_ok=False);cnf.to_file(model/'instance.cnf')
 for f,data in [('parameters.json',p),('mapping.json',mapping),('build_command.json',{'argv':sys.argv,'cnf_sha256':hashlib.sha256((model/'instance.cnf').read_bytes()).hexdigest()})]:(model/f).write_text(json.dumps(data,indent=2)+'\n')
 for f in ['pair_union_bound.py','binary_cardinality.py']:shutil.copyfile(H/f,model/f)
 subprocess.run([sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--parameters',str(model/'parameters.json'),'--mapping',str(model/'mapping.json'),'--out',str(out),'--kind','cnf','--engine','kissat','--seconds',str(a.seconds)],check=True)
 r=json.loads((out/'result.json').read_text())
 if r['status']=='sat':replay(out,mapping,p);r['independent_family_replay_checked']=True;(out/'result.json').write_text(json.dumps(r,indent=2)+'\n')
 print(json.dumps(r,indent=2))
if __name__=='__main__':main()
