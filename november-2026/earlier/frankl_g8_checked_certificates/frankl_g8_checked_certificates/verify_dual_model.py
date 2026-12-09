#!/usr/bin/env python3
"""Pure standard-library replay for a SAT model from dual_types_sat.py."""
import argparse
import json
from pathlib import Path


def union_closure(generators):
    family={0}
    for G in generators:
        family |= {A|G for A in tuple(family)}
    return family


def verify(data):
    assert data['status']=='sat'
    p=data['parameters'];n,g,m=p['n'],p['g'],p['m']
    H=data['selected_types']
    assert len(H)==n==len(set(H)) and H==sorted(H)
    assert all(0<T<1<<g for T in H)
    assert all(T.bit_count()<=p['max_generator_degree'] for T in H)
    D=union_closure(H)
    assert D==set(data['dual_members']) and len(D)==m
    generators=[sum(1<<j for j,T in enumerate(H) if T&(1<<i)) for i in range(g)]
    assert all(generators)
    F=union_closure(generators)
    assert len(F)==m and 0 in F and ((1<<n)-1) in F
    assert all((A|B) in F for A in F for B in F)
    images={sum(1<<j for j,T in enumerate(H) if T&U!=T) for U in D}
    assert images==F
    frequencies=[sum(bool(A&(1<<j)) for A in F) for j in range(n)]
    assert all(f<=p['frequency_cap'] for f in frequencies)
    assert all(frequencies[j]+sum(T&U==T for U in D)==m for j,T in enumerate(H))
    if p.get('irreducible_types'):
        for T in H:assert T not in union_closure([R for R in H if R!=T])
    if p.get('minimum_nonempty_member_size') is not None:
        assert min(A.bit_count() for A in F if A)>=p['minimum_nonempty_member_size']
    if p.get('fix_degree_three_type'):assert 7 in H
    if p.get('require_degree_three_type'):assert any(T.bit_count()==3 for T in H)
    if not p.get('generator_redundancy_allowed',True):
        actual=[]
        for A in F-{0}:
            below=0
            for B in F:
                if B!=A and B|A==A:below|=B
            if below!=A:actual.append(A)
        assert len(set(generators))==g and set(actual)==set(generators)
    if p.get('minimum_nonempty_member_size_exact'):
        assert min(G.bit_count() for G in generators)==p['minimum_nonempty_member_size']
    critical=[j for j,f in enumerate(frequencies) if 2*f==m-1]
    if p.get('minimum_pair_deletion_cuts'):
        for i,G in enumerate(generators):
            for G2 in generators[i+1:]:assert any(not (G|G2)&(1<<j) for j in critical)
    if p.get('critical_pair_types'):
        T,R=p['critical_pair_types']
        assert H.index(T) in critical and H.index(R) in critical
        assert sum((T|R)&U==(T|R) for U in D)==n+1
    if p.get('maximal_filter_cut'):
        maximal=[j for j,T in enumerate(H) if not any(T!=R and T&R==T for R in H)]
        assert all(p['frequency_cap']-2<=frequencies[j]<=p['frequency_cap'] for j in maximal)
        assert sum(frequencies[j]<p['frequency_cap'] for j in maximal)<=1
        assert all(frequencies[j]<=p['frequency_cap']-3 for j in range(n) if j not in maximal)
        assert len(maximal)>=p.get('min_maximal_types',0)
    assert sum(2*f==m-1 for f in frequencies)>=p.get('min_critical',0)
    return {'members':m,'points':n,'all_pairwise_unions_checked':m*m,
            'frequencies':frequencies,'strict_counterexample':all(2*f<m for f in frequencies)}


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('model');a=ap.parse_args()
    print(json.dumps(verify(json.loads(Path(a.model).read_text())),indent=2))
