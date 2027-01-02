"""Standard-library checker for the new finite steps. Run with Python >=3.10."""
import json
from collections import Counter
from functools import reduce
from itertools import combinations, permutations, product
from operator import or_
from pathlib import Path

if not __debug__:
    raise RuntimeError('Enable assertions')
def load(name):
    return json.loads(Path(__file__).with_name(name).read_text())

def bits(n):
    return [1<<i for i in range(n.bit_length()) if n>>i&1]

def verify(edges, masses, unrestricted):
    assert len(set(edges))==len(edges) and all(3<=x.bit_count()<=5 for x in edges)
    assert all(type(v) is int and v>=0 for v in masses)
    V=bits(reduce(or_,edges))
    L={i:[x for x in edges if x&i] for i in V}
    slots=[(i,x) for i in V for x in L[i]]
    a=dict(zip(slots,masses,strict=True))
    w={i:sum(a[i,x] for x in L[i]) for i in V}
    assert min(w.values())>0
    checks=0
    for i in V:
        U=reduce(or_,L[i])^i
        for j in range(1,U.bit_count()+1):
            for subset in combinations(bits(U),j):
                s=sum(subset)
                if not unrestricted and any((x^i)!=s and (x&s)==(x^i) for x in L[i]):
                    continue
                cost=sum(a[i,x]*((1<<(x&s).bit_count())-1) for x in L[i])
                assert cost<=sum(w[v] for v in subset),(edges,i,s)
                checks+=1
    return checks

# Sort the incidence columns, then minimize over row orderings.
def key(H):
    points=bits(reduce(or_,H))
    return min(tuple(sorted(sum(1<<i for i,e in enumerate(seq) if e&v)
                            for v in points)) for seq in permutations(H))
D=[7,11,52,224]
P=[7,28,112,448]
allowed=[D[:j] for j in (2,3,4)]+[P[:j] for j in (1,2,3,4)]
legal={key(H) for H in allowed}
needed=set()
for H in allowed:
    V=reduce(or_,H)
    for T in combinations(bits(V)+[4096,8192],3):
        t=sum(T)
        if t not in H and t&V:needed.add(key(H+[t]))
needed-=legal
amount=0
for H,m in load('connected.json'):
    assert all(e.bit_count()==3 for e in H)
    needed.remove(key(H))
    amount+=verify(H,m,False)
assert not needed
print('Connected augmentations',len(load('connected.json')),amount)

# Enumerate all triples on the union of one, two or three D components.
# Independently reduce by twin swaps and by permutations of components.
def trace(x,j):
    for i in [0,2*j-2]:
        if (x>>i)&3==2:x-=1<<i
    return x
def assemble(pieces):
    H=[]; e=0; offset=0
    for j,s in pieces:
        H.extend(t<<offset for t in D[:j])
        e|=s<<offset
        offset+=2*j
    return H+[e]
def variants(x):
    return (x.bit_count(),x)
expected={}
for length in (1,2,3):
    for sizes in product([2,3,4],repeat=length):
        if list(sizes)!=sorted(sizes):continue
        for points in combinations(range(2*sum(sizes)),3):
            e=sum(1<<i for i in points)
            pieces=[]
            for j in sizes:
                x=e%4**j
                e//=4**j
                if x==0 or any(x&t==t for t in D[:j]):break
                pieces.append((j,trace(x,j)))
            else:
                pieces.sort(key=lambda p:(p[1].bit_count(),p))
                expected[tuple(assemble(pieces))]='triple'

# Extras meeting the first component. No restriction on the remaining traces.
for size in (4,5):
    for length in range(2,size+1):
        for vertices in combinations(range(4*length),size):
            x=sum(1<<i for i in vertices)
            a=trace(x%16,2)
            if not a or any(a&t==t for t in D[:2]):continue
            rest=sorted([trace((x>>(4*j))%16,2) for j in range(1,length)],key=variants)
            if 0 in rest:continue
            H=assemble([(2,i) for i in [a]+rest])
            e=H.pop()
            for j,r in enumerate(rest,1):
                for k in range(4):
                    if r>>k&1 or (size==4 and a==13 and length==2):
                        H.extend(t|(1<<(4*j+k)) for t in [7,11])
            H.append(e)
            if (a,*rest) in ((4,4,4,4,4),(3,4,4,4),(13,4,4)):
                H.extend([(t<<4)|1024 for t in [7,11]])
            expected[tuple(H)]='four' if size==4 else 'five'
counts=Counter();checks=Counter()
for H,m in load('allocations.json'):
    kind=expected.pop(tuple(H))
    counts[kind]+=1
    checks[kind]+=verify(H,m,kind!='five')
assert not expected
print('Counts',counts)
print('Nonempty tests',checks)


# Four-set incidence calculation. All its forbidden templates are checked
# for positive price at every point, needed by the two-stage payment proof.
from itertools import combinations_with_replacement
def verified(name):
    table=set()
    total=0
    for H,m in load(name+'.json'):
        total+=verify(H,m,False)
        table.add(tuple(H))
    print(name,len(table),total)
    return table
directions=verified('directions')
for j in [3,4]:
    H=D[:j]
    candidates=[sum(x) for x in combinations([1<<u for u in range(2*j)],4)
                if sum(x)!=15 and any(t&sum(x)==t for t in H)]
    for Z in combinations(sorted(candidates),2 if j==3 else 1):
        directions.remove(tuple(H)+Z)
for i,j in combinations_with_replacement([2,3,4],2):
    A=D[:i]
    B=[x<<(2*i) for x in D[:j]]
    L=[x|(1<<b) for x in A for b in range(2*i,2*(i+j))]
    R=[y|(1<<b) for y in B for b in range(2*i)]
    N=2*i*j
    banned=set()
    for x,y in product(L,R):
        row=tuple(A+B+[x,y])
        if row in directions:
            directions.remove(row)
            banned.add((x,y))
    # Any N-1 directed edges using both directions include some opposite pair.
    # Recurse only on left choices retaining at least one compatible right edge.
    def extend(X,index,Y):
        if X:
            for Z in combinations(Y,N-1-len(X)):
                directions.remove(tuple(A+B)+X+Z)
        if len(X)==N-2:return
        for p in range(index,N):
            Z=[y for y in Y if (L[p],y) not in banned]
            if Z:extend(X+(L[p],),p+1,Z)
    extend((),0,R)
assert not directions

light=verified('light')
# Split a core-free four-set into all unordered local trace types.
pieces=[(j,x) for j in (2,3,4) for x in range(1,4**j)
        if x.bit_count()<=4 and trace(x,j)==x and all(x&t!=t for t in D[:j])]
pieces.sort(key=lambda p:(p[1].bit_count(),p))
def splits(left=4,least=0):
    if left==0:
        yield ()
        return
    for i in range(least,len(pieces)):
        k=pieces[i][1].bit_count()
        if k>left:break
        for rest in splits(left-k,i): yield (pieces[i],)+rest
residual=[]
for p in splits():
    row=tuple(assemble(p))
    if row in light:light.remove(row)
    else:
        assert len(p)>1
        residual.append(p)
assert not light and len(residual)==11
print('Core-free crossing types left',len(residual))

# On every ordered pair touched, at least one forward set is missing.
overlap=verified('overlap')
for p in residual:
    offsets=[sum(2*j for j,x in p[:r]) for r in range(len(p))]
    for i,j in permutations(range(len(p)),2):
        v=min(bits(p[j][1]))<<offsets[j]
        for fixed in combinations([7,11],1 if len(p)==2 else 2):
            overlap.remove(tuple(assemble(p)+[(t<<offsets[i])|v for t in fixed]))

# Identify components touched by two distinct four-sets.
def swaps(j,m):
    values={m}
    for i in (0,2*j-2):
        values.update([v^(3<<i) for v in values if (v>>i)&3 in (1,2)])
    return sorted(values)
def normalize(j,x,y):
    # First minimize x. The stabilizer of x can still swap equal bits.
    return (j,x,min(z for z in swaps(j,y)
                    if all((x>>i)&3 in (0,3) or ((y^z)>>i)&3==0 for i in (0,2*j-2))))
pairkeys=set()
for p,q in product(residual,repeat=2):
    for h in range(2,min(len(p),len(q))+1):
        for I in combinations(range(len(p)),h):
            for J in permutations(range(len(q)),h):
                if [p[i][0] for i in I]!=[q[j][0] for j in J]:continue
                for Y in product(*(swaps(*q[j]) for j in J)):
                    labels=dict(zip(I,Y))
                    rows=[normalize(j,x,labels.get(i,0)) for i,(j,x) in enumerate(p)]
                    rows.extend((j,0,y) for i,(j,y) in enumerate(q) if i not in J)
                    if any(x!=y for j,x,y in rows):pairkeys.add(tuple(sorted(rows)))
for pairs in pairkeys:
    row=assemble([(j,x) for j,x,y in pairs])
    row.append(assemble([(j,y) for j,x,y in pairs])[-1])
    overlap.remove(tuple(row))
assert not overlap
print('Identified pairs',len(pairkeys))
print('PASS')
