#!/usr/bin/env python3
"""Generator-independent 28-member avoiding section on at most twelve coordinates."""
import argparse,hashlib,json,shutil,subprocess,sys
from pathlib import Path
from pysat.formula import CNF,IDPool
from binary_cardinality import BinaryCardinality,neg
from frequency_order import count_bits,greater_equal
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--sanity',choices=['boolean','missing_union']);ap.add_argument('--seconds',type=int,default=900);ap.add_argument('--irred-cuts',action='store_true');ap.add_argument('--min-irred',type=int,default=8);ap.add_argument('--engine',choices=['cadical195','kissat'],default='cadical195');ap.add_argument('--support-lower',type=int,default=0);ap.add_argument('--deletion3',action='store_true');a=ap.parse_args()
if a.sanity=='boolean':
 n=12;m=16;cap=8;minimum=3;ordered=True;pin=sorted(sum(7<<(3*i) for i in range(4) if k&(1<<i)) for k in range(16));name='generic_sanity_boolean'
elif a.sanity=='missing_union':
 n=3;m=4;cap=3;minimum=1;ordered=False;pin=[0,1,2,7];name='generic_sanity_missing_union'
else:n=12;m=28;cap=14;minimum=3;ordered=True;pin=None;name='generic_section28'
if a.irred_cuts:name+=f'_irred{a.min_irred}'
name+=f'_delete{3 if a.deletion3 else 0}_support{a.support_lower}'
pool=IDPool();cnf=CNF();b=BinaryCardinality(pool,cnf);rows=[[False]*n]+[[pool.id() for _ in range(n)] for _ in range(m-1)]
for i,row in enumerate(rows):
 if i:b.add(row,minimum,'atleast')
 for v in range(n):b.clause(neg(row[v]),rows[-1][v])
# Strict numeric sorting by an explicitly witnessed most significant difference.
for A,B in zip(rows,rows[1:]):
 witnesses=[]
 for v in range(n):
  w=pool.id();witnesses.append(w);b.clause(-w,neg(A[v]));b.clause(-w,B[v])
  for h in range(v+1,n):b.clause(-w,neg(A[h]),B[h]);b.clause(-w,A[h],neg(B[h]))
 b.clause(*witnesses)
proper_outputs={k:[] for k in range(1,m)}
for i in range(1,m-1):
 for j in range(i+1,m-1):
  choices=[]
  for k in range(j,m):
   w=pool.id();choices.append(w)
   if k>j:proper_outputs[k].append(w)
   for x,y,z in zip(rows[i],rows[j],rows[k]):b.clause(-w,neg(x),z);b.clause(-w,neg(y),z);b.clause(-w,x,y,neg(z))
  b.clause(*choices)
for v in range(n):b.add([row[v] for row in rows],cap,'atmost')
if ordered:
 counts=[count_bits(b,[row[v] for row in rows],m.bit_length()) for v in range(n)]
 for left,right in zip(counts,counts[1:]):greater_equal(b,right,left)
 b.add([row[-1] for row in rows],cap,'equals')
if a.irred_cuts:
 abundant=[]
 for v in range(n):
  c=pool.id();abundant.append(c);b.add([row[v] for row in rows],cap,'atleast',gate=c)
 irreducible=[]
 for k in range(1,m):
  ws=proper_outputs[k]
  if ws:
   r=pool.id()
   for w in ws:b.clause(-w,r)
   b.clause(-r,*ws)
  else:r=False
  irreducible.append(neg(r));omissions=[]
  for v in range(n):
   z=pool.id();omissions.append(z);b.clause(-z,abundant[v]);b.clause(-z,neg(rows[k][v]))
  b.clause(r,*omissions)
 b.add(irreducible,a.min_irred,'atleast')
if a.support_lower:b.add(rows[-1],a.support_lower,'atleast')
if a.deletion3:
 assert a.irred_cuts and m==2*cap
 import itertools
 near=[]
 for v in range(n):
  c=pool.id();near.append(c);b.add([row[v] for row in rows],cap-1,'atleast',gate=c)
 for K in itertools.combinations(range(1,m),3):
  witnesses=[]
  for v in range(n):
   high=pool.id();low=pool.id();witnesses.extend([high,low]);b.clause(-high,abundant[v]);b.clause(-low,near[v])
   for i,j in itertools.combinations(K,2):b.clause(-high,neg(rows[i][v]),neg(rows[j][v]))
   for i in K:b.clause(-low,neg(rows[i][v]))
  b.clause(*[neg(irreducible[k-1]) for k in K],*witnesses)
if pin is not None:
 for row,mask in zip(rows,pin):
  for v,lit in enumerate(row):b.clause(lit if mask&(1<<v) else neg(lit))
model=H/(name+'_model');out=H/name;model.mkdir(exist_ok=False)
cnf.to_file(model/'instance.cnf')
p={'n_max':n,'members':m,'frequency_cap':cap,'minimum_nonempty_size':minimum,'frequency_order':ordered,'maximum_frequency_equals_cap':ordered,'allow_zero_and_duplicate_columns':True,'minimum_actual_irreducibles':a.min_irred if a.irred_cuts else 0,'irreducible_omits_abundant_point':a.irred_cuts,'variables':cnf.nv,'clauses':len(cnf.clauses),'pin':pin,'minimum_active_support':a.support_lower,'three_irreducible_deletion_cut':a.deletion3,'argv':sys.argv}
(model/'parameters.json').write_text(json.dumps(p,indent=2)+'\n');(model/'mapping.json').write_text(json.dumps({'rows':rows},indent=2)+'\n')
for f in ['generic_section.py','binary_cardinality.py','frequency_order.py']:shutil.copyfile(H/f,model/f)
subprocess.run([sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--out',str(out),'--kind','cnf','--engine',a.engine,'--seconds',str(a.seconds)],check=True)
r=json.loads((out/'result.json').read_text())
if r['status']=='sat':
 pos={int(v) for v in (out/'model.txt').read_text().split() if v not in ['v','0'] and int(v)>0}
 F=[sum(1<<v for v,lit in enumerate(row) if lit is True or not isinstance(lit,bool) and lit in pos) for row in rows]
 assert len(F)==len(set(F))==m and F==sorted(F) and F[0]==0
 assert all(A|B in F for A in F for B in F)
 freq=[sum(bool(A&(1<<v)) for A in F) for v in range(n)]
 assert max(freq)<=cap and min(A.bit_count() for A in F if A)>=minimum
 if ordered:assert freq==sorted(freq) and max(freq)==cap
 if pin is not None:assert F==pin
 if a.irred_cuts:
  irreducible=[]
  for A in F:
   if not A:continue
   below=0
   for B in F:
    if B!=A and B&A==B:below|=B
   if below!=A:irreducible.append(A)
  assert len(irreducible)>=a.min_irred
  assert all(any(freq[v]==cap and not A&(1<<v) for v in range(n)) for A in irreducible)
 if a.support_lower:assert F[-1].bit_count()>=a.support_lower
 if a.deletion3:
  import itertools
  for K in itertools.combinations(irreducible,3):
   remaining=set(F)-set(K);assert max(sum(bool(A&(1<<v)) for A in remaining) for v in range(n))>=cap-1
 replay={'parameters':p,'family':F,'frequencies':freq,'all_ordered_unions_checked':m*m,'actual_frankl_counterexample':max(freq)*2<m,'scope':'Avoiding section or sanity family, not an extension to a 55-member family.'}
 (out/'independent_family_replay.json').write_text(json.dumps(replay,indent=2)+'\n');print(json.dumps(replay,indent=2))
