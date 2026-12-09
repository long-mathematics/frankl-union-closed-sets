#!/usr/bin/env python3
"""Byte-exact independent invocation of all 32 marked incidence constructions."""
import hashlib,json
from pathlib import Path
from pysat.formula import CNF,IDPool
from binary_cardinality import BinaryCardinality
from frequency_order import count_bits,greater_equal

H=Path(__file__).resolve().parent;out=H/'maximal9_rebuilds';out.mkdir(exist_ok=False)
base=H/'incidence_g11_n13_bound55_model'
mapping=json.loads((base/'mapping.json').read_text())
X={int(t):v for t,v in mapping['types'].items()}
Y={int(t):v for t,v in mapping['members'].items()}
bounds={r['case_id']:r for r in json.loads((H/'catalog_fibre_bounds.json').read_text())['cases']}
plan=json.loads((H/'maximal9_search'/'plan.json').read_text())['remaining']
records=[]
for i,item in enumerate(plan):
    case=item['small_type_case'];small=set(case['pairs']+case['singletons'])
    cnf=CNF(from_file=base/'instance.cnf')
    for T,x in X.items():
        if T.bit_count()<=2:cnf.append([x if T in small else -x])
    for P in case['pairs']:
        supers=[x for T,x in X.items() if T.bit_count()==3 and T&P==P]
        if P in item['maximal_pairs']:
            for x in supers:cnf.append([-x])
        else:cnf.append(supers)
    b=BinaryCardinality(IDPool(start_from=cnf.nv+1),cnf);groups={}
    for j in range(11):groups.setdefault(tuple(bool(T>>j&1) for T in sorted(small)),[]).append(j)
    sums=[count_bits(b,[x for T,x in X.items() if T>>j&1],8) for j in range(11)]
    for group in groups.values():
        for j,k in zip(group,group[1:]):greater_equal(b,sums[k],sums[j])
    bound=bounds[case['case_id']];z=sum(1<<j for j in bound['zero_projection_generators'])
    b.add([y for U,y in Y.items() if U&z==U],55//bound['projection_members'],'atmost')
    target=out/f'assignment_{i:02}.cnf';cnf.to_file(target)
    expected=H/'maximal9_search'/f'assignment_{i:02}_model'/'instance.cnf'
    actual=hashlib.sha256(target.read_bytes()).hexdigest()
    assert actual==hashlib.sha256(expected.read_bytes()).hexdigest(),i
    records.append({'assignment':i,'cnf_sha256':actual,'verified':True})
(out/'rebuild_verification.json').write_text(json.dumps({'all_32_exact_byte_rebuilds_passed':True,'models':records},indent=2)+'\n')
print('All 32 byte-exact rebuilds passed.')
