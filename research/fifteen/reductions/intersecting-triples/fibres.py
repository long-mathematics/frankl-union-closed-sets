"""Exhaust all occupied trace families stable under the two triples."""
from pathlib import Path
import json
from itertools import permutations

HERE=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError("Enable assertions.")

def verify(name):
    data=json.loads((HERE/(name+'.json')).read_text())
    W=data['weights']
    n=len(W)
    N=1<<n
    t=data['threshold']
    T=data['triples']
    assert (n,T)==((4,[7,11]) if name=='D2' else (5,[7,28]))
    G={0,*T,N-1}
    def act(p,x):
        return sum(1<<p[j] for j in range(n) if x>>j&1)
    group=[p for p in permutations(range(n)) if {act(p,x) for x in T}==set(T)]
    assert sorted(tuple(p) for p in data['permutations'])==group
    reps=[min(act(p,x) for p in group) for x in range(N)]
    S=sorted(set(reps))
    cost=[sum(w for j,w in enumerate(W) if x>>j&1)-t for x in range(N)]
    assert all(cost[reps[x]]==cost[x] for x in range(N))
    rows=json.loads((HERE/(name+'facet0.json')).read_text())
    columns=[]
    for row in rows:
        assert len(row)==len(S) and all(type(w)==int for w in row)
        columns.append(tuple(row[S.index(y)] for y in reps))
    tests=[(1,0,50,0),(7,4,342,-40),(3,8,90,-80)] if n==4 else [(1,0,69,0),(3,16,-145,-368)]
    for d,a,b,c in tests:
        columns.append(tuple(a-d*cost[x]+b*(x==N-1)+(c-b)*(x==0) for x in range(N)))
    # A restricted score only applies to fibres avoiding the named traces.
    # The last flag extends the test to all impure fibres.
    extra=[]
    if name=='P2':
        for miss,w,impure in [
            ([1,3],[0,0,1,1,1],False),
            ([1,9],[4,6,10,5,5],True),
            ([4,5,12],[1,1,1,1,1],True)]:
            assert min(w)>=0 and sum(w)>0
            extra.append((sum(1<<x for x in miss),impure))
            columns.append(tuple(sum(w)-2*sum(v for j,v in enumerate(w) if x>>j&1) for x in range(N)))
    active=[0]*len(extra)
    standard=len(columns)-len(extra)
    # Every included set has already been checked for all unions with
    # larger included masks. Require these upper masks before branching.
    need=[sum(1<<z for z in {x|g for g in G}-{x}) for x in range(N)]
    tab=[tuple(row[x] for row in columns) for x in range(N)]
    pair=[[1<<(x|y) for y in range(N)] for x in range(N)]
    def visit(x,chosen,A,scores):
        if x<0:
            assert max(scores[:standard])<=0,(A,scores)
            for i,(mask,impure) in enumerate(extra):
                if not (chosen&mask) or (impure and not chosen&1):
                    active[i]+=1
                    assert scores[standard+i]<=0,(i,A)
            return 1
        count=visit(x-1,chosen,A,scores)
        if need[x]&~chosen:return count
        extended=chosen|(1<<x)
        if all(extended & pair[x][y] for y in A):
            count+=visit(x-1,extended,A+(x,),tuple(a+b for a,b in zip(scores,tab[x])))
        return count
    count=visit(N-2,1<<(N-1),(N-1,),tab[N-1])
    print(name,count,'occupied fibres,',standard,'linear tests, restricted counts',active)
    assert count==(2216 if n==4 else 808154)
if __name__=='__main__':
    for name in ('D2','P2'):verify(name)
