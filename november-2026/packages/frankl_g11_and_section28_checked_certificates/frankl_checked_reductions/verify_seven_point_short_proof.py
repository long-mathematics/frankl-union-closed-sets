#!/usr/bin/env python3
"""Direct exact replay of six symmetric inequality classes, no LP input."""
from fractions import Fraction as Q
from pathlib import Path
import collections,json
H=Path(__file__).resolve().parent
A=7;B=120;V=127;sets=[0]+[T for T in range(1,128) if T.bit_count()>=3]
c={T:Q(0) for T in sets};rhs=Q(0);rows=collections.Counter()
# Weighted 2*d_i-M rows; in the half-frequency case their RHS is zero.
for i in range(7):
    w=Q(16) if i<3 else Q(25,4)
    for T in sets:c[T]+=w*(1 if T>>i&1 else -1)
    rows['inside_half' if i<3 else 'outside_half']+=1
# Since A is a member, closure gives x_T-x_(A union T)<=0.
weights={(0,3):Q(73,2),(1,2):Q(47,3),(1,3):Q(9,2)}
for T in sets:
    key=((T&A).bit_count(),(T&B).bit_count())
    if key in weights:
        w=weights[key];assert T|A!=T;c[T]+=w;c[T|A]-=w
        rows[str(key)]+=1
# The B coordinate set need not itself be a family member. These are
# unconditional Horn inequalities x_T+x_B-x_(T union B)<=1.
for T in sets:
    if (T&A).bit_count()==1 and (T&B).bit_count()==2:
        w=Q(4,3);c[T]+=w;c[B]+=w;c[T|B]-=w;rhs+=w
        rows['B_join_(1,2)']+=1
assert c[0]==-73 and c[A]==23 and c[V]==73 and rhs==24
assert all(value>=1 for T,value in c.items() if T)
groups=collections.defaultdict(list)
for T,value in c.items():groups[(T&A).bit_count(),(T&B).bit_count()].append(value)
table=[]
for (a,b),values in sorted(groups.items()):
    assert len(set(values))==1
    table.append({'a':a,'b':b,'number_of_variables':len(values),'coefficient_each':str(values[0])})
# Relative to M, the empty/anchor/top corrections are -74,+22,+72.
offset=(c[0]-1)+(c[A]-1)+(c[V]-1);assert offset==20
assert rhs-offset==4
# For general maximum frequency D, the seven half-row RHSs sum to
# 73*(2D-M). Therefore M+20 <= 73*(2D-M)+24.
report={'verified':True,'source_of_weights':'Explicit constants in this standalone checker; no solver or producer certificate imported.',
        'row_counts':dict(rows),'coefficient_table':table,'closure_rhs':str(rhs),
        'lower_bound_on_weighted_LHS':'M+20','half_frequency_consequence':'M<=4',
        'nontrivial_general_frequency_consequence':'37*M<=73*D+2',
        'minimum_support_scope':'Exactly7 active points with a triple; no-triple and smaller-support cases handled in the written proof.'}
(H/'seven_point_short_proof_replay.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
