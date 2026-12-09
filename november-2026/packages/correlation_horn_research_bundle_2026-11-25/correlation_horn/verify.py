#!/usr/bin/env python3
"""Independent finite-set and Horn-model replay, standard library only.

The Horn enumeration uses Python set intersections of explicitly evaluated
truth tables, independently of the C++ bitset evaluator and census.
"""
import argparse, hashlib, itertools, json
from fractions import Fraction
from pathlib import Path

HERE=Path(__file__).resolve().parent
def stats(F,n):
    F=set(F);M=len(F);d=[sum(i in {j for j in range(n) if a>>j&1} for a in F) for i in range(n)]
    q=[M-t for t in d]
    joint=[[sum(not(a>>i&1) and not(a>>j&1) for a in F) for j in range(n)] for i in range(n)]
    active={i for i in range(n) if d[i]};rare={i for i in active if 2*d[i]<M};abundant=active-rare
    edges={i:{j for j in active-{i} if 2*joint[i][j]<=q[i]} for i in active}
    negative={i:{j for j in rare-{i} if M*joint[i][j]<q[i]*q[j]} for i in rare}
    reachable={}
    for i in rare:
        seen={i};todo=[i]
        while todo:
            for j in edges[todo.pop()]-seen: seen.add(j);todo.append(j)
        reachable[i]=seen
    return dict(M=M,degrees=d,avoiding=q,joint_avoiding=joint,
                union_closed=all(a|b in F for a in F for b in F),
                one_step_failures=sorted(i for i in rare if not(edges[i]&abundant)),
                path_failures=sorted(i for i in rare if not(reachable[i]&abundant)),
                rare_negative_graph_has_isolated_vertex=not rare or any(not negative[i] for i in rare),
                rare_witness_graph_has_sink=not rare or any(not(edges[i]&rare) for i in rare),
                rare=sorted(rare),abundant=sorted(abundant),
                edges={str(i):sorted(v) for i,v in edges.items()})

def small_replay():
    counts=[0,0,0,0,0,0];families=0;rare_count=0
    for choice in range(1<<15):
        F=[0]+[a for a in range(1,16) if choice>>(a-1)&1]
        if not all(a|b in F for a in F for b in F):continue
        s=stats(F,4);families+=1;rare_count+=len(s['rare'])
        counts[0]+=not s['rare_negative_graph_has_isolated_vertex'];counts[1]+=not s['rare_witness_graph_has_sink']
        counts[2]+=bool(s['one_step_failures']);counts[3]+=bool(s['path_failures'])
        compensation=False
        for x,y in itertools.combinations(s['rare'],2):
            if y in s['edges'][str(x)] and x in s['edges'][str(y)]:
                compensation|=max(s['degrees'][z] for z in range(4) if z not in (x,y))<min(s['avoiding'][x],s['avoiding'][y])
        counts[4]+=compensation;counts[5]+=bool(s['rare'] and not s['abundant'])
    old=json.loads((HERE/'census_n4.json').read_text())
    assert families==old['families'] and rare_count==old['rare_coordinates']
    assert counts==[v['failing_families'] for v in old['candidates'].values()]
    example=[0,5,10,12,13,14,15];s=stats(example,4)
    assert s['union_closed'] and s['degrees']==[3,3,5,5]
    assert not s['rare_negative_graph_has_isolated_vertex'] and not s['rare_witness_graph_has_sink']
    rules=[({2},0),({3},1),({0,3},2),({1,2},3)]
    models=[]
    for a in range(16):
        S={i for i in range(4) if a>>i&1}
        if all(not P<=S or h in S for P,h in rules):models.append(a)
    assert sorted(15-a for a in models)==example
    return {'passed':True,'families':families,'rare_coordinates':rare_count,'failure_counts':counts,'seven_set_obstruction':s}

def horn_replay(n):
    universe=tuple(range(1<<n));full_mask=(1<<len(universe))-1
    states={full_mask};stage_counts=[];presentations=1
    for h in range(n):
        pairs=list(itertools.combinations([i for i in range(n) if i!=h],2));options=[]
        for P,Q in itertools.combinations(pairs,2):
            if set(P)&set(Q):continue
            models=[]
            for a in universe:
                S={i for i in range(n) if a>>i&1}
                if (not set(P)<=S or h in S) and (not set(Q)<=S or h in S):models.append(a)
            options.append(sum(1<<a for a in models))
        presentations*=len(options)
        states={s&o for s in states for o in options};stage_counts.append(len(states))
    # Complementing each member reverses the 2^n-bit family membership string.
    families=sorted(int(format(s,f'0{1<<n}b')[::-1],2) for s in states)
    actual=[int(line) for line in (HERE/f'horn_n{n}_families.txt').read_text().splitlines()]
    assert families==actual
    return {'passed':True,'n':n,'presentations':presentations,'distinct_families':len(families),'stage_counts':stage_counts,
            'family_list_sha256':hashlib.sha256((HERE/f'horn_n{n}_families.txt').read_bytes()).hexdigest()}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--horn',type=int);a=p.parse_args()
    r=horn_replay(a.horn) if a.horn else small_replay()
    name=f'horn_n{a.horn}_independent_replay.json' if a.horn else 'small_independent_replay.json'
    (HERE/name).write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
