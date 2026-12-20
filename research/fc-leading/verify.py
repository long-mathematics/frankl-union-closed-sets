"""Independent exact replay of the 17 triple-pattern certificates used.
No import of the inherited verifier. Python 3.10+, stdlib only.
"""
import json
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
D=json.loads(Path(__file__).resolve().parent.parent.joinpath('four-sets','certificates.json').read_text())
COMMON={10,12,13,14,15,16}
ROBUST=set(range(17))-COMMON
def B(x):return ('B',x)
def R(x):return ('R',x)
def F(t,z):return ('F',t,z)


def cone(i):
    T,common,d,w,terms=D[str(i)]
    assert type(common)==bool and common==(i in COMMON) and d>0 and all(x>0 for x in w)
    assert len(set(T))==len(T) and all(t.bit_count()==3 for t in T)
    N=1<<len(w); S=10**9
    from functools import reduce
    from operator import or_
    assert reduce(or_,T)==N-1
    if common: assert 4*d<=4*sum(w)<=25*d
    seen={T[0]}
    for _ in T: seen|={t for t in T if any(t&u for u in seen)}
    assert len(seen)==len(T)
    def indep(x):return not any(x&t==t for t in T)
    def decode(x):
        assert 0<=x<2*N
        if x<N:return B(x)
        assert indep(x-N);return R(x-N)
    target=Counter()
    for x in range(N):
        score=sum(w[j]*(2*((x>>j)&1)-1) for j in range(len(w)))
        target[B(x)]+=7*S*score
        if common and indep(x):
            target[B(x)]+=7*S*d;target[R(x)]-=7*S*d
        if not common:
            for t in T:
                assert 0<t<N
                if x&t==t:
                    target[B(x)]-=7*S*d
                    target[F(t,x)]+=(111 if i==2 else 66)*S*d
                elif x&t==0:target[B(x)]+=7*S*d
    def reaches_common(x,z):
        x=x%N;assert x!=z and x&z==x
        done={x}
        while True:
            new=done|{q|t for q in done for t in T if (q|t)&z==q|t}
            if new==done:break
            done=new
        assert z in done
    def reaches_robust(x,z,steps):
        assert 0<=x<N
        done={x}
        while True:
            new=done|{y for t,y in steps if any(q|t==y for q in done)}
            if new==done:break
            done=new
        assert z in done
    for desc,mu in terms:
        assert type(mu)==int and mu>=0
        op,*args=desc
        pos=[];neg=[]
        if common:
            if op=='u':
                x,=args;assert 0<=x<N and indep(x)
                pos=[R(x)];neg=[B(x)]
            elif op=='s':
                z,x=args;assert 0<=z<N
                reaches_common(x,z);pos=[B(z)];neg=[decode(x)]
            else:
                assert op=='j'
                z,x,y=args;assert 0<=y<N and 0<=z<N
                reaches_common(x,z);reaches_common(y,z)
                pos=[B(z),B((x%N)|y)];neg=[decode(x),B(y)]
        else:
            if op=='s':
                t,z,x=args;steps=[(t,z)];neg=[B(x)];pos=[B(z)]
            else:
                assert op=='j'
                z,x,y,steps=args;neg=[B(x),B(y)];pos=[B(z),B(x|y)]
            assert 0<=z<N
            for t,y in steps:
                assert t in T and 0<=y<N and t&y==t
                pos.append(F(t,y))
            for _,x in neg:reaches_robust(x,z,steps)
        for key in pos:target[key]-=7*mu
        for key in neg:target[key]+=7*mu
    low=sum(min(0,v) for v in target.values())
    assert low>-S,(i,low)
    return low

def branch13():
    # On 5 points, two core points and three singleton leaves.
    T,tree=D['13'];assert T==[7,11,19]
    N=32; S=10**8
    # Rows constant + coefficients >=0, in the original serialized order.
    rows=[]
    for x in range(N):
        for y in range(x):
            if y&x!=y:rows.append((1,Counter({B(x|y):1,B(x):-1,B(y):-1})))
    for x in range(N):
        rows.append((0,Counter({R(x):1,B(x):-1})))
        for t in T:rows.append((0,Counter({B(x|t):1,R(x):-1})))
        for y in range(N):
            c=Counter();c[B(x|y)]+=1;c[R(x)]-=1;c[B(y)]-=1
            rows.append((1,c))
    base=Counter()
    for x in range(N):
        score=sum((75 if j<2 else 50)*(2*((x>>j)&1)-1) for j in range(5))
        base[B(x)]=S*(score+48);base[R(x)]=-48*S
    def key(i):
        assert 0<=i<2*N
        return B(i) if i<N else R(i-N)
    def walk(node,fix):
        if node and type(node[0])==int:
            x,l,r=node;k=key(x);assert k not in fix
            return walk(l,{**fix,k:0})+walk(r,{**fix,k:1})
        rem=base.copy();const=0
        for j,m in node:
            assert type(m)==int and m>=0 and 0<=j<len(rows)
            a,c=rows[j];const-=m*a
            for k,v in c.items():rem[k]-=m*v
        low=const+sum(v*fix[k] if k in fix else min(0,v) for k,v in rem.items())
        assert low>-S
        return 1
    return walk(tree,{})

def canon(A):
    m=len(A)
    return min(tuple(A[p[i]][p[j]] for i,j in combinations(range(m),2)) for p in permutations(range(m)))
def graph_of(T):
    pts=Counter(j for t in T for j in range(t.bit_length()) if t>>j&1)
    assert max(pts.values())<=2
    return [[(x&y).bit_count() if i!=j else 0 for j,y in enumerate(T)] for i,x in enumerate(T)]
def subcanon(A,I):return canon([[A[i][j] for j in I] for i in I])
def graph_check():
    ids=[3,4,5,6,7,8,9,10,11,12,15,16]
    pats={i:(len(D[str(i)][0]),canon(graph_of(D[str(i)][0]))) for i in ids}
    def cycle(m):
        A=[[0]*m for _ in range(m)]
        for j in range(m):
            z=(j+1)%m; A[j][z]=A[z][j]=2 if j==0 else 1
        return canon(A)
    assert pats[3]==(3,cycle(3)) and pats[8]==(4,cycle(4))
    def has(A):
        return any(subcanon(A,I)==sig for m,sig in pats.values() for I in combinations(range(len(A)),m))
    # Any induced claw at a degree-3 vertex, with its neighbors; and
    # each possible completion of the three paths with chords.
    counts=[]
    for seq in (None,(2,1,2),(2,1,1,2),(2,1,1,1)):
        m=4 if seq is None else len(seq)+1
        known={(0,j):1 for j in (1,2,3)} if seq is None else {(j,j+1):v for j,v in enumerate(seq)}
        free=[ij for ij in combinations(range(m),2) if ij not in known]
        count=0
        for vals in product(range(3),repeat=len(free)):
            A=[[0]*m for _ in range(m)]
            for (i,j),v in list(known.items())+list(zip(free,vals)):
                A[i][j]=A[j][i]=v
            if max(map(sum,A))>3:continue
            assert has(A),(seq,A)
            count+=1
        counts.append(count)
    # All abstract simple 3-edge vertex links on at most six vertices.
    # Use support-union isomorphism, not degree sequence.
    def hcanon(T):
        pts=sorted({j for t in T for j in t})
        return len(pts),min(tuple(sorted(sum(1<<p[pts.index(j)] for j in t) for t in T)) for p in permutations(range(len(pts))))

    masks=lambda t:[j for j in range(t.bit_length()) if t>>j&1]
    wanted={hcanon([masks(t) for t in D[str(i)][0]]) for i in [0,1,2,13,14]}
    # Sanity: five link types: all include a common center, use up to 7 points.
    assert len(wanted)==5
    seen=set()
    for edges in combinations(list(combinations(range(1,7),2)),3):
        sig=hcanon([(0,*e) for e in edges]);seen.add(sig)
        assert sig in wanted
    assert seen==wanted
    return counts

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Run with assertions enabled")
    def check_types(x):
        if type(x)==list:
            for y in x:check_types(y)
        else:assert type(x) in (int,str)
    for i in range(17):
        a=D[str(i)]
        check_types(a if i==13 else [a[0]]+a[2:])
        print(i,'branch leaves' if i==13 else 'residual',branch13() if i==13 else cone(i))
    print('Graph completion counts:',graph_check())
    print('PASS independent integer certificates and local patterns')
