#!/usr/bin/env python3
"""Independent exact verification of a section LP contradiction; standard library only."""
import json
from fractions import Fraction
from pathlib import Path
H=Path(__file__).resolve().parent;P=H/'universe_lp_probe/n7_s3';data=json.loads((P/'exact_integer_matrix.json').read_text());cert=json.loads((P/'exact_farkas_certificate.json').read_text());n=7;s=3
sets=data['sets'];assert sets==[0]+[A for A in range(1,128) if A.bit_count()>=3];index={A:i for i,A in enumerate(sets)}
assert data['lower_bounds']==[0]*len(sets) and data['upper_bounds']==[1]*len(sets)
def validate(r):
 name=r['name'];sense=r['sense'];rhs=r['rhs'];terms=sorted(r['coeff'])
 if name=='members':expected=[[i,1] for i in range(len(sets))];assert sense=='=' and rhs==28
 elif name in ['empty','top','anchor']:
  A={'empty':0,'top':127,'anchor':7}[name];expected=[[index[A],1]];assert sense=='=' and rhs==1
 elif name.startswith('degree_'):
  v=int(name.split('_')[1]);assert 0<=v<7;expected=[[i,1] for i,A in enumerate(sets) if A>>v&1];assert sense=='<' and rhs==14
 elif name=='minimum_layer':
  expected=[[i,1] for i,A in enumerate(sets) if A.bit_count()==3];assert sense=='>' and rhs==13
 else:
  _,a,b=name.split('_');A=int(a);B=int(b);C=A|B;assert A in index and B in index and A!=B and C not in [A,B]
  expected=[[index[A],1],[index[B],1],[index[C],-1]];assert sense=='<' and rhs==1
 assert terms==sorted(expected)
coef=[Fraction(0)]*len(sets);rhs=Fraction(0);indices=set()
for i,text in cert['multipliers']:
 assert i not in indices;indices.add(i);r=data['rows'][i];validate(r);v=Fraction(text)
 assert r['sense']=='=' or (r['sense']=='<' and v>=0) or (r['sense']=='>' and v<=0)
 rhs+=v*r['rhs']
 for j,a in r['coeff']:coef[j]+=v*a
minimum=sum(min(Fraction(0),a) for a in coef);assert minimum>rhs
assert str(minimum)==cert['minimum_over_box'] and str(rhs)==cert['combined_rhs'] and str(minimum-rhs)==cert['positive_gap']
result={'verified':True,'nonzero_constraint_multipliers':len(indices),'all_rows_independently_reconstructed':True,'arithmetic':'fractions.Fraction; exact integer input matrix','combined_rhs':str(rhs),'minimum_over_0_1_box':str(minimum),'strict_gap':str(minimum-rhs),'combined_coefficients':list(map(str,coef))}
(P/'independent_exact_replay.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='combined_coefficients'}))
