#!/usr/bin/env python3
"""Exact section model selecting actual sets from a fixed Boolean universe.

The support size is exact; equal nonzero columns are permitted. Mathematical
models are saved before solving. No SAT assignment is accepted without replay.
"""
import argparse,hashlib,json,shutil,sys
from pathlib import Path
from pysat.formula import CNF,IDPool
from binary_cardinality import BinaryCardinality,neg
from frequency_order import count_bits,greater_equal

def build(n,m,cap,minimum=3,min_irred=8,deletion=True,pin=None,ordered=True,anchor=None):
 pool=IDPool();cnf=CNF();b=BinaryCardinality(pool,cnf)
 sets=[0]+[A for A in range(1,1<<n) if A.bit_count()>=minimum]
 x={A:pool.id() for A in sets};b.clause(x[0]);b.clause(x[(1<<n)-1])
 b.add(list(x.values()),m,'equals')
 for i,A in enumerate(sets):
  for B in sets[i+1:]:
   C=A|B
   if C!=A and C!=B:b.clause(-x[A],-x[B],x[C])
 degrees=[];abundant=[]
 for v in range(n):
  column=[x[A] for A in sets if A&(1<<v)]
  b.add(column,cap,'atmost');degrees.append(count_bits(b,column,len(sets).bit_length()))
  c=pool.id();abundant.append(c);b.add(column,cap,'atleast',gate=c)
 b.clause(*abundant)
 groups=[list(range(n))] if anchor is None else [[v for v in range(n) if anchor&(1<<v)],[v for v in range(n) if not anchor&(1<<v)]]
 if ordered:
  for group in groups:
   for left,right in zip(group,group[1:]):greater_equal(b,degrees[right],degrees[left])
 if anchor is not None:b.clause(x[anchor])
 layer_lower=max(0,(minimum+1)*(m-1)+n-minimum-1-cap*n) if n>minimum else 0
 if layer_lower:b.add([x[A] for A in sets if A.bit_count()==minimum],layer_lower,'atleast')
 irred={}
 for A in sets[1:]:
  covered=[]
  for v in range(n):
   if not A&(1<<v):continue
   proper=[x[B] for B in sets[1:] if B!=A and B&A==B and B&(1<<v)]
   if not proper:covered.append(False);continue
   c=pool.id();covered.append(c)
   for w in proper:b.clause(-w,c)
   b.clause(-c,*proper)
  # reducible means that the union of all selected proper members equals A.
  if False in covered:r=False
  else:
   r=pool.id()
   for c in covered:b.clause(-r,c)
   b.clause(r,*map(neg,covered))
  if r is False:irred[A]=x[A]
  else:
   z=pool.id();irred[A]=z;b.clause(-z,x[A]);b.clause(-z,-r);b.clause(-x[A],r,z)
  if deletion:b.clause(-irred[A],*[abundant[v] for v in range(n) if not A&(1<<v)])
 b.add(list(irred.values()),min_irred,'atleast')
 if pin is not None:
  assert set(pin)<=set(sets)
  for A,v in x.items():b.clause(v if A in pin else -v)
 parameters={'encoding':'fixed-universe actual sets','n_exact_support':n,'members':m,'frequency_cap':cap,'minimum_nonempty_size':minimum,'minimum_actual_irreducibles':min_irred,'irreducible_omits_abundant_point':deletion,'frequency_order':ordered,'frequency_order_groups':groups,'anchor_member':anchor,'minimum_layer_lower_bound':layer_lower,'maximum_frequency_equals_cap':True,'pin':pin,'variables':cnf.nv,'clauses':len(cnf.clauses)}
 return cnf,parameters,{'members':x,'irreducibles':irred,'abundant':abundant}

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,required=True);ap.add_argument('--members',type=int,default=28);ap.add_argument('--cap',type=int,default=14);ap.add_argument('--minimum',type=int,default=3);ap.add_argument('--min-irred',type=int,default=8);ap.add_argument('--anchor-triple',action='store_true');ap.add_argument('--anchor-size',type=int);ap.add_argument('--out',type=Path,required=True);a=ap.parse_args()
 if a.anchor_triple:assert a.n in [7,8] and (a.members,a.cap,a.minimum)==(28,14,3),'Triple existence reduction only proved for supports7,8.'
 anchor_size=3 if a.anchor_triple else a.anchor_size
 if anchor_size is not None:assert anchor_size==a.minimum
 cnf,p,mapping=build(a.n,a.members,a.cap,a.minimum,a.min_irred,anchor=(1<<anchor_size)-1 if anchor_size else None)
 a.out.mkdir(exist_ok=False);cnf.to_file(a.out/'instance.cnf')
 (a.out/'parameters.json').write_text(json.dumps(p,indent=2)+'\n');(a.out/'mapping.json').write_text(json.dumps(mapping,indent=2)+'\n')
 (a.out/'build_command.json').write_text(json.dumps({'argv':sys.argv,'cnf_sha256':hashlib.sha256((a.out/'instance.cnf').read_bytes()).hexdigest()},indent=2)+'\n')
 for name in ['universe_section.py','binary_cardinality.py','frequency_order.py']:shutil.copyfile(Path(__file__).parent/name,a.out/name)
 print(json.dumps(p,indent=2))
if __name__=='__main__':main()
