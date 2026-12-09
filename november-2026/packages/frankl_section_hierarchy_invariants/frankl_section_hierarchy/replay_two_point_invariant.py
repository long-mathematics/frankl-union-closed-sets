#!/usr/bin/env python3
"""Direct set-count sanity for the pair-avoiding formulas, independent of CNFs."""
import itertools,json
from pathlib import Path

def abundant(F,n):
    return len(F)<=1 or any(2*sum(bool(A&(1<<u)) for A in F)>=len(F) for u in range(n))

n=4;top=(1<<n)-1;crown={top}|{top^(1<<i) for i in range(n)}
optional=sorted(set(range(1<<n))-crown);families=identities=closed=0
for mask in range(1<<len(optional)):
    R={optional[i] for i in range(len(optional)) if mask>>i&1}
    F=R|crown
    if 0 not in F or len(F)%2!=1:continue
    families+=1;k=(len(F)-1)//2
    d=[sum(bool(A&(1<<u)) for A in F) for u in range(n)]
    delta=[k-du for du in d]
    def r(*points):
        bits=sum(1<<i for i in points)
        return sum(A&bits==bits for A in R)
    is_closed=all(A|B in F for A in F for B in F)
    if is_closed:closed+=1
    for u,v in itertools.combinations(range(n),2):
        section={A for A in F if not A&((1<<u)|(1<<v))}
        assert len(section)==n+delta[u]+delta[v]+r(u,v)
        witnesses=[]
        for w in range(n):
            if w in (u,v):continue
            actual=sum(bool(A&(1<<w)) for A in section)
            formula=k-n-delta[w]-r(u,w)-r(v,w)+r(u,v,w)
            assert actual==formula
            lhs=delta[u]+delta[v]+2*delta[w]+r(u,v)+2*(r(u,w)+r(v,w)-r(u,v,w))
            assert (2*actual>=len(section))==(lhs<=2*k-3*n)
            identities+=1
            if 2*actual>=len(section):witnesses.append(w)
        if is_closed and len(section)>1:assert witnesses

# Single-point avoiding abundance does not imply the pair condition for
# arbitrary incidence data. This deliberately NON-closed fixture is not a
# counterexample and is not admitted as a union-closed SAT family.
n2=5;top2=(1<<n2)-1
fixture={0,1,2,4,7,top2}|{top2^(1<<i) for i in range(n2)}
assert len(fixture)==11
single=[abundant({A for A in fixture if not A&(1<<u)},n2) for u in range(n2)]
pair={A for A in fixture if not A&24}
missing=sorted({A|B for A in fixture for B in fixture}-fixture)
assert all(single) and not abundant(pair,n2) and missing
result={'all_direct_count_identities_passed':True,'normalized_odd_crown_families':families,
 'point_pair_witness_checks':identities,'union_closed_families_in_test':closed,
 'strict_strength_fixture':{'family':sorted(fixture),'all_single_avoiding_sections_abundant':True,
 'bad_pair':[3,4],'pair_section':sorted(pair),'pair_frequencies':[sum(bool(A&(1<<i)) for A in pair) for i in range(n2)],
 'union_closed':False,'missing_unions':missing,'counterexample_claim':False}}
Path(__file__).with_name('two_point_invariant_replay.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
