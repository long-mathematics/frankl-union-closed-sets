#!/usr/bin/env python3
"""Average the sharp seven-point certificate over S3 x S4, exactly."""
import collections,itertools,json
from fractions import Fraction
from pathlib import Path
H=Path(__file__).resolve().parent;P=H/'seven_point_size_bound'
matrix=json.loads((P/'exact_integer_matrix.json').read_text())
cert=json.loads((P/'exact_dual_bound.json').read_text())
perms=[a+b for a in itertools.permutations(range(3)) for b in itertools.permutations(range(3,7))]
assert len(perms)==144
def transform(A,p):return sum(1<<p[i] for i in range(7) if A>>i&1)
weights=collections.defaultdict(Fraction)
for i,w in cert['multipliers']:
    name=matrix['rows'][i]['name'];weight=Fraction(w)/144
    for perm in perms:
        if name in ['empty','top','anchor']:key=name
        elif name.startswith('half_degree_'):key='half_degree_'+str(perm[int(name.split('_')[-1])])
        else:
            _,a,b=name.split('_');a,b=sorted([transform(int(a),perm),transform(int(b),perm)])
            key=f'join_{a}_{b}'
        weights[key]+=weight
sets=[0]+[a for a in range(1,128) if a.bit_count()>=3]
coeff={a:Fraction(0) for a in sets};rhs=Fraction(0);row_groups=collections.defaultdict(list)
for name,w in weights.items():
    if name in ['empty','top','anchor']:
        A={'empty':0,'top':127,'anchor':7}[name];coeff[A]+=w;rhs+=w;key=name
    elif name.startswith('half_degree_'):
        v=int(name.split('_')[-1]);assert w>=0
        for A in sets:coeff[A]+=w*(1 if A>>v&1 else -1)
        key='half_inside_anchor' if v<3 else 'half_outside_anchor'
    else:
        _,a,b=name.split('_');A=int(a);B=int(b);assert A in coeff and B in coeff and A|B not in [A,B] and w>=0
        coeff[A]+=w;coeff[B]+=w;coeff[A|B]-=w;rhs+=w
        if A==7 or B==7:
            T=B if A==7 else A;key=f'anchor_join_a{(T&7).bit_count()}_b{(T&120).bit_count()}'
        else:
            assert 120 in [A,B];T=B if A==120 else A
            assert (T&7).bit_count()==1 and (T&120).bit_count()==2
            key='outside_top_join_a1_b2'
    row_groups[key].append(w)
groups=[]
for key,values in sorted(row_groups.items()):
    assert len(set(values))==1
    groups.append({'row_orbit':key,'rows':len(values),'multiplier_each':str(values[0])})
columns=collections.defaultdict(list)
for A,value in coeff.items():columns[(A&7).bit_count(),(A&120).bit_count()].append(value)
column_groups=[];correction=Fraction(0)
for key,values in sorted(columns.items()):
    assert len(set(values))==1
    extra=max(Fraction(0),1-values[0]);correction+=len(values)*extra
    column_groups.append({'a':key[0],'b':key[1],'columns':len(values),'coefficient_each':str(values[0]),'box_correction_each':str(extra)})
assert rhs+correction==4
result={'exactly_verified':True,'group_order':144,'row_orbits':groups,'column_orbits':column_groups,
        'weighted_rhs':str(rhs),'box_correction':str(correction),'member_bound':str(rhs+correction),
        'all_inequality_multipliers_nonnegative':True,'all_rows_reconstructed_from_set_union':True}
(P/'symmetric_exact_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
