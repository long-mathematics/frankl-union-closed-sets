#!/usr/bin/env python3
"""Extract an exact size/maximum-degree invariant from the checked certificate."""
import json,subprocess,sys
from fractions import Fraction
from pathlib import Path
H=Path(__file__).resolve().parent;P=H/'universe_lp_probe/n7_s3'
subprocess.run([sys.executable,str(H/'replay_farkas.py')],check=True,stdout=subprocess.DEVNULL)
matrix=json.loads((P/'exact_integer_matrix.json').read_text());cert=json.loads((P/'exact_farkas_certificate.json').read_text());mcoef=dcoef=constant=Fraction(0);coeff=[Fraction(0)]*len(matrix['sets'])
for i,text in cert['multipliers']:
 row=matrix['rows'][i];w=Fraction(text);name=row['name']
 if name=='members':mcoef+=w
 elif name.startswith('degree_'):assert w>=0;dcoef+=w
 else:
  assert name!='minimum_layer';constant+=w*row['rhs']
 for j,a in row['coeff']:coeff[j]+=w*a
assert min(coeff)>=0 and (mcoef,dcoef,constant)==(-94,172,125)
cases=[{'members':m,'maximum_degree_atmost':d,'contradiction_gap':str(-(mcoef*m+dcoef*d+constant))} for m,d in [(28,14),(29,15),(30,15)]]
assert all(Fraction(c['contradiction_gap'])>0 for c in cases)
r={'verified':True,'inequality':'94*M <= 172*D + 125','M':'number of members','D':'maximum point frequency','scope':'Normalized union-closed family on at most7 active points, every nonempty member size>=3.','anchored_certificate_coefficients':{'members':str(mcoef),'degree_cap':str(dcoef),'constant':str(constant)},'all_combined_variable_coefficients_nonnegative':True,'no_triple_case':'On7 points, incidence counting gives4*M<=7*D+1, which implies the displayed bound for M>=0.','smaller_support':'Duplicate a point column to reach7 active points; membership, closure, family size and maximum frequency are preserved.','excluded_parameter_pairs':cases}
(H/'seven_point_parametric_bound.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
