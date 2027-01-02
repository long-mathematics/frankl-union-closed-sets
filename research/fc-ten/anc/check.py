"""Rank ten upper bound. Integer masks, rational prices. Python 3.10+."""
from itertools import product
from fractions import Fraction as F
from math import lcm
if not __debug__: raise RuntimeError('enable assertions')

# At a,b,c,d respectively, masses on abc, abd, E.
FIXED = {
 1: ((2,1,2),(2,2,0),(3,0,0),(0,3,0)),
 4: ((2,1,0),(2,1,0),(2,0,2),(0,2,0)),
 3: ((1,1,1),(1,1,1),(2,0,0),(0,2,0)),
 5: ((4,5,4),(6,5,0),(7,0,3),(0,8,0)),
 12: ((3,3,0),(3,3,0),(4,0,2),(0,4,2))
}
SPECIAL=((5,5,1),(5,5,1),(8,0,0),(0,8,0))
# x=13. Keys are actual source intersections with the first block.
ADAPT=[
 {0:(6,2,1),2:(2,7,0),4:(6,0,3),8:(0,6,3),12:(8,0,1)},
 {0:(4,4,0),1:(4,4,0),4:(8,0,0),8:(0,8,0),12:(8,0,0)},
 {s:((7,0,0) if s&2 else (5,0,2)) for s in (0,1,2,8,9,10)},
 {s:((0,7,0) if s&2 else (0,5,2)) for s in (0,1,2,4,5,6)}
]
P={x:list(map(sum,row)) for x,row in FIXED.items()}
P[13]=[9,8,7,7]
NORMAL=[21,21,16,16]
BONUS=[12,12,9,9]
def g(p):
    return F(3*p[0]+3*p[1]+p[2]+p[3],13)
def subsets(x):
    y=x
    while True:
        yield y
        if not y:return
        y=(y-1)&x
def weight(p,s):
    return sum(a for i,a in enumerate(p) if s>>i&1)
def chain(x,special=0):
    blocks=[P[x]]
    h=g(P[x])
    for j in range(1,5):
        p=[a*h for a in BONUS] if j==special else [a*h/2 for a in NORMAL]
        blocks.append(p)
        h+=g(p)
    return blocks,h
def cheapest(x):
    blocks,h=chain(x)
    W=sorted(sum(blocks[1:],[])+[h]*9)
    assert max(blocks[1]+blocks[2])<min(blocks[3]+blocks[4]+[h])
    return W[:7]+[W[8]] if x==3 else W[:10-x.bit_count()]
def fixed(x,rows,p,tail,base=0,negative=False):
    assert len(tail)+x.bit_count()==10
    edges=[7,11,x+16*((1<<len(tail))-1)]
    count=0
    for i,row in enumerate(rows):
        assert sum(row)+base==p[i] and min(row)>=0
        links={}
        for e,a in zip(edges,row):
            if e>>i&1:links[e^(1<<i)]=a
            else:assert a==0
        for s in subsets(((1<<(4+len(tail)))-1)^(1<<i)):
            if any(s!=t and s&t==t for t in links):continue
            cost=sum(a*((1<<(s&t).bit_count())-1) for t,a in links.items())
            if cost>weight(p+tail,s):
                assert negative,(x,i,s,cost,weight(p+tail,s))
                return
            count+=1
    assert not negative
    return count

def adaptive():
    full=(1<<11)-1
    edges=[7,11,full^2]
    p=P[13]+cheapest(13)
    count=0
    for i,table in enumerate(ADAPT):
        v=1<<i
        internal=[e^v for e in edges[:2] if e&v]
        assert set(table)=={q for q in subsets(15^v) if not any(t&q==t for t in internal)}
        for row in table.values():
            assert sum(row)==p[i] and min(row)>=0
            assert all(a==0 or e&v for a,e in zip(row,edges))
        for q in subsets(15^v):
            for s in subsets(q|(full^15)):
                if not s or any(t&q==t and s&t!=s for t in internal):continue
                budget=weight(p,s)
                charge={0:0}
                for d in subsets(s):
                    if d:
                        row=table.get(q&~d,(0,0,0))
                        charge[d]=sum(a for a,e in zip(row,edges) if d&e==d)
                # Superset transform over all differences containing H.
                for j in range(11):
                    if s>>j&1:
                        for H in subsets(s^(1<<j)):
                            charge[H]+=charge[H|(1<<j)]
                for H,total in charge.items():
                    assert (1+H.bit_count())*total<=budget+(p[i] if H else 0),(i,q,s,H,total)
                    count+=1
    return count
def patterns(n,links):
    cube=range(1<<n)
    ok=[a for a in cube if not any(a&g==g for g in links)]
    for mask in range(1,1<<len(ok)):
        D={a for j,a in enumerate(ok) if mask>>j&1}
        if any((a&~(1<<j)) not in D for a in D for j in range(n)):continue
        # y is minimal outside D above x iff y minus each extra bit belongs to D.
        candidates=[]
        for y in cube:
            if y in D:continue
            L=[x for x in D if x&y==x and all((y^(1<<j)) in D
                for j in range(n) if (y^x)>>j&1)]
            if L:candidates.append((y,L))
        for bits in range(1,1<<len(D)):
            X={a for j,a in enumerate(sorted(D)) if bits>>j&1}
            if any((a|b) in D and (a|b) not in X for a in X for b in X):continue
            charges=[]
            for y,L in candidates:
                R=0
                C=y
                for x in L:
                    if x in X:
                        R|=y^x
                        C&=y^x
                if R:charges.append((R,C.bit_count()))
            yield len(X),charges

def check_local(n,links,targets):
    # All costs precomputed as integers with one common denominator per target.
    tables=[]
    for p,v,mass in targets:
        unit=lcm(*(F(z).denominator for z in [*p,v,mass]))*60
        values={}
        for s,c in product(range(1,1<<n),range(n+1)):
            a=weight(p,s)
            cap=min(a,F(a+v,1+c))
            assert (unit*cap).denominator==1
            values[s,c]=int(cap*unit)
        tables.append((values,int(unit*mass)))
    count=0
    for size,charges in patterns(n,links):
        for values,bill in tables:
            assert sum(values[z] for z in charges)>=bill*size,(n,size,charges,bill)
        count+=1
    print("Slice size",n,"patterns",count,"price lists",len(tables))

if __name__=='__main__':
    assert set(P)=={a+4*b for a,b in product((0,1,3),repeat=2)}-{0,7,15}
    print('Fixed tests',sum(fixed(x,row,P[x],cheapest(x)) for x,row in FIXED.items()))
    print('Adaptive tests',adaptive())
    A,_=chain(3)
    fixed(3,FIXED[3],A[0],A[1]+A[2],negative=True)
    print('Single bonus escapes as expected')
    for j in (1,2):
        A,_=chain(3,j)
        h=sum(g(p) for p in A[:j])
        assert A[j]==[u*h for u in BONUS]
        b=fixed(3,FIXED[3],A[0],A[1]+A[2])
        c=fixed(3,SPECIAL,BONUS,[a/h for a in A[j+1]+A[j+2]],1)
        print('Overlap distance',j,b,c)
    check_local(2,[3],[([21,21],16,14)])
    check_local(3,[3,5],[([21,16,16],21,19)])
    check_local(4,[7,11],[(p,g(p),g(p)) for p in [*P.values(),NORMAL,BONUS]])
    print('PASS')
