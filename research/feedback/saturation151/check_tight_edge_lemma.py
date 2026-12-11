#!/usr/bin/env python3
"""Exact local checks supporting the tight-column edge-base proofs."""
from itertools import combinations
import json

def union_closed(rows):
    rows=set(rows)
    return all(a|b in rows for a in rows for b in rows)

def intersections(rows):
    rows=tuple(rows)
    result=set()
    for mask in range(1,1<<len(rows)):
        selected=[rows[i] for i in range(len(rows)) if mask>>i&1]
        value=selected[0]
        for row in selected[1:]:
            value &= row
        result.add(value)
    return result

def main():
    counts=dict(union_closed_families_of_size_at_most_three=0,
                seven_row_intersection_configurations=0,
                five_or_six_row_union_closed_base_families=0,
                degree_two_stabilizer_obstructions=0,
                four_vertex_graphs_without_disjoint_edges=0)
    for q in range(6):
        for a in range(1,min(3,1<<q)+1):
            for Q0 in combinations(range(1<<q),a):
                if not union_closed(Q0): continue
                counts["union_closed_families_of_size_at_most_three"]+=1
                closure=intersections(Q0)
                assert len(closure)<=1<<(a-1)
                chain=all(u&v in (u,v) for u in Q0 for v in Q0)
                if chain: assert len(closure)==a
                if a==2:
                    assert chain
                    assert a+len(closure)<=4
                if a==3 and len(closure)==4:
                    counts["seven_row_intersection_configurations"]+=1
                    y=1<<q
                    P=set(closure)|{row|y for row in Q0}
                    assert len(P)==7 and union_closed(P)
                    assert sum(bool(row&y) for row in P)==3
                    assert all(sum(bool(row&(1<<i)) for row in P) in (0,4,7) for i in range(q))
    for q in range(1,5):
        cube=range(1<<q)
        for r in (5,6):
            if r>1<<q: continue
            for rows in combinations(cube,r):
                P=set(rows)
                if not union_closed(P): continue
                counts["five_or_six_row_union_closed_base_families"]+=1
                top=0
                for row in P: top|=row
                stabilizers=[A for A in cube if A|top==top and all(A|B in P for B in P)]
                for i in range(q):
                    y=1<<i
                    if sum(bool(B&y) for B in P)!=2: continue
                    candidates=[A for A in stabilizers if A&y]
                    assert candidates
                    common=top
                    for A in candidates: common &= A
                    assert common!=y
                    counts["degree_two_stabilizer_obstructions"]+=1
    edges=list(combinations(range(4),2))
    min_full_surplus=min_residual_surplus=100
    for mask in range(1<<len(edges)):
        chosen=[edge for i,edge in enumerate(edges) if mask>>i&1]
        if any(set(a).isdisjoint(b) for a,b in combinations(chosen,2)): continue
        counts["four_vertex_graphs_without_disjoint_edges"]+=1
        degrees=[sum(v in edge for edge in chosen) for v in range(4)]
        full_surplus=sum(2-min(d,2) for d in degrees)
        residual_surplus=sum(d<=1 for d in degrees)
        assert full_surplus>=2 and residual_surplus>=1
        min_full_surplus=min(min_full_surplus,full_surplus)
        min_residual_surplus=min(min_residual_surplus,residual_surplus)
    assert min_full_surplus==2 and min_residual_surplus==1
    print(json.dumps(dict(status="PASS",**counts),indent=2))

if __name__=="__main__":
    if not __debug__: raise RuntimeError("Assertions must be enabled")
    main()
