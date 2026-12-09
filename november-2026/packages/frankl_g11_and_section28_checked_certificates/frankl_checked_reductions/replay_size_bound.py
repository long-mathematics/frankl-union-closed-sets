#!/usr/bin/env python3
"""Verify a global size upper bound using only exact rational arithmetic."""
import json
from fractions import Fraction
from pathlib import Path
H=Path(__file__).resolve().parent;P=H/'seven_point_size_bound';m=json.loads((P/'exact_integer_matrix.json').read_text());certificate=json.loads((P/'exact_dual_bound.json').read_text());sets=m['sets'];assert sets==[0]+[A for A in range(1,128) if A.bit_count()>=3];index={A:i for i,A in enumerate(sets)}
assert m['objective']==[1]*len(sets) and m['lower_bounds']==[0]*len(sets) and m['upper_bounds']==[1]*len(sets)
coeff=[Fraction(0)]*len(sets);rhs=Fraction(0);seen=set()
for i,text in certificate['multipliers']:
 assert i not in seen;seen.add(i);r=m['rows'][i];name=r['name'];y=Fraction(text)
 if name in ['empty','top','anchor']:
  expected=[[index[{'empty':0,'top':127,'anchor':7}[name]],1]];assert r['sense']=='=' and r['rhs']==1
 elif name.startswith('half_degree_'):
  v=int(name.split('_')[-1]);assert 0<=v<7;expected=[[j,1 if A>>v&1 else -1] for j,A in enumerate(sets)];assert r['sense']=='<' and r['rhs']==0
 else:
  _,a,b=name.split('_');A=int(a);B=int(b);C=A|B;assert A in index and B in index and A!=B and C not in [A,B]
  expected=[[index[A],1],[index[B],1],[index[C],-1]];assert r['sense']=='<' and r['rhs']==1
 assert sorted(r['coeff'])==sorted(expected) and (r['sense']=='=' or y>=0)
 rhs+=y*r['rhs']
 for j,c in r['coeff']:coeff[j]+=y*c
correction=sum(max(Fraction(0),1-c) for c in coeff);upper=rhs+correction
assert str(rhs)==certificate['dual_sum_rhs'] and str(correction)==certificate['box_correction'] and str(upper)==certificate['bound'] and upper==4
result={'verified':True,'exact_member_upper_bound':str(upper),'nonzero_multipliers':len(seen),'all_rows_independently_reconstructed':True,'dual_sum_rhs':str(rhs),'box_correction':str(correction),'arithmetic':'Standard-library Fraction only','scope':'Union-closed family on seven active points, containing empty and a triple, minimum nonempty size3, all point frequencies at most half the member count.'}
(P/'independent_exact_replay.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
