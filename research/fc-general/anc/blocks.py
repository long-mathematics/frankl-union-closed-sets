"""Independent check by local source traces and sorted prefix prices.
A fixed row supports an additional edge using t later points.
Only its mass contributes to the exponential cost in t.
"""
from fractions import Fraction as F
from itertools import combinations,product
if not __debug__:raise RuntimeError('Enable assertions')
def subsets(A):
    for r in range(len(A)+1):
        for t in combinations(sorted(A),r):yield set(t)

V=set("abcd")
C=[set("abc"),set("abd")]
single={'a':'212 220 300 030','c':'210 210 202 020',
        'ab':'111 111 200 020','ac':'454 650 703 080','cd':'330 330 402 042'}
def fixed(v,p,key,row,incoming=0):
    assert sum(row)+incoming==p[v]
    edges=C+[set(key)]
    assert all(m>=0 and (not m or v in e) for m,e in zip(row,edges))
    M=0
    for R in subsets(V-{v}):
        if any(v in e and e-{v}<R for e in C):continue
        charge=sum(m*(2**len(R&e)-1) for m,e in zip(row,edges))
        assert charge<=sum(p[u] for u in R)
        if not any(v in e and e-{v}<=R for e in C):
            M=max(M,row[2]*2**len(R&edges[-1]))
    return M

def adaptive(p):
    codes={'a':{'':'621','b':'270','c':'603','d':'063','cd':'801'},
           'b':{'':'440','a':'440','c':'800','d':'080','cd':'800'}}
    n=M=0
    for v in sorted(V):
        points=V-{v}
        def free(s):return not any(v in e and e<=s|{v} for e in C)
        rows=[]
        for s in subsets(points):
            if not free(s):continue
            if v in codes:code=codes[v][''.join(sorted(s))]
            else:code={'c':['502','700'],'d':['052','070']}[v]['b' in s]
            row=list(map(int,code))
            assert sum(row)==p[v] and all(v in e or not z for e,z in zip(C+[set('acd')],row))
            rows.append((s,row))
        for q in subsets(points):
            allowed=q.copy()
            for e in C:
                if v in e and e<=q|{v}:allowed&=e
            for B in subsets(allowed):
                for J in subsets(B):
                    base=tail=0
                    for s,row in rows:
                        if not q-B<=s<=q-J:continue
                        d=q-s
                        if d:base+=sum(w for e,w in zip(C+[set('acd')],row) if d<=e)
                        if d<=set('acd'):tail+=row[2]
                    b=1+len(J)
                    cost=sum(p[u] for u in B)
                    assert b*base<=cost+(p[v] if J else 0)
                    if free(q):
                        assert b*tail<=cost+p[v]
                        M=max(M,b*tail)
                    if B:n+=1
    assert n==140 and M==8
    return M

def g(p):return F(3*sum(p[:2])+sum(p[2:]),13)
def normal(h):return [h*x for x in (F(21,2),F(21,2),8,8)]
def prefix(L):
    L=sorted(L)
    return min(sum(L[:i])/(2**i-1) for i in range(1,len(L)+1))

W=[F(21,2),F(21,2),F(8),F(8)]
X=[F(300),F(300),F(201),F(201)]
T=[F(21,2),F(21,2),F(9),F(8)]
A=[F(23,2),F(21,2),F(8),F(8)]
U=[F(3),F(3),F(2),F(2)]
D=[F(3),F(3),F(7,3),F(2)]
def chain(P,choices):
    G=[list(map(F,P))]
    for B in choices:
        h=sum(map(g,G))
        G.append([x*h for x in B])
        assert min(G[-1])>=h
    return G,sum(map(g,G))
def start(x):
    if x=='acd':
        p=[9,8,7,7]; M=adaptive(dict(zip('abcd',p)))
    else:
        rows=[list(map(int,s)) for s in single[x].split()]
        p=list(map(sum,rows)); P=dict(zip('abcd',p))
        M=max(fixed(v,P,x,r) for v,r in zip('abcd',rows))
    return p,M
def seed():
    for x in list(single)+['acd']:
        p,M=start(x)
        blocks,h=chain(p,[W]*4)
        L=sorted(sum(blocks[1:],[]))
        assert g(p)>=1 and M<=8
        assert L[7]<L[8] and h>L[9]
        Q=L[:7]+L[8:9] if x=='ab' else L[:10-len(x)]
        assert prefix(Q)>=M
        print('localization',x,p,M,prefix(Q))

def first(P):
    p=dict(zip('abcd',P))
    assert all(fixed(v,p,'ab',[1,1,1])==2 for v in 'ab')
    assert fixed('d',p,'ab',[0,2,0])==0
    if P==U:assert fixed('c',p,'ab',[2,0,0])==0
    else:
        assert P==D
        for x in ['c','ac','cd','acd']:
            assert fixed('c',p,x,[F(11,6),0,F(1,2)])<=2

def raised():
    for j,B in product([1,2],[A,T]):
        first(U)
        p=dict(zip('abcd',B))
        special='a' if B==A else 'c'
        assert all(b==w+(v==special) for b,w,v in zip(B,W,'abcd'))
        if B==A:
            for x in ['a','ab']:
                assert fixed('a',p,x,[4,4,F(5,2)],1)<=5
        else:
            for x in ['c','ac','cd','acd']:
                assert fixed('c',p,x,[F(13,2),0,F(3,2)],1)<=6
        steps=[W]*4
        steps[j-1]=B
        b,_=chain(U,steps)
        h=sum(map(g,b[:j]))
        first8=prefix(b[1]+b[2])
        second8=prefix(b[j+1]+b[j+2])/h
        assert first8>=2 and second8>=6
        if j==1:assert prefix(b[2])/h>=6
        assert 12*sum(map(g,b[:3]))>=6*h*2**(4*(2-j))
        print('raised',j,special,'first',first8,'second',second8)
    first(D)
    for p,M,r in [(D,2,8),(U,2,7),([5,4,3,3],2,8)]:
        b,h=chain(p,[W,W])
        assert prefix(sorted(b[1]+b[2])[:r])>=M
        assert 12*h>=M*2**r
        print('initial',p,'through',r,'ratio',prefix(sorted(b[1]+b[2])[:r]),'next h',h)
def repeated():
    p=dict(zip('abcd',X))
    for v in 'ab':
        assert fixed(v,p,'ab',[101,101,97],1)==194
    assert fixed('c',p,'ab',[200,0,0],1)==0
    assert fixed('d',p,'ab',[0,200,0],1)==0
    b=[X]
    for i in range(2):b.append(normal(1+sum(map(g,b))))
    h=1+sum(map(g,b))
    assert h==F(18747760,2197)>2**12
    assert prefix(b[1]+b[2])>=194
    assert prefix(sum(b,[]))>=12
    print('repeated','factor',h,'last eight',prefix(b[1]+b[2]),'all twelve',prefix(sum(b,[])))
if __name__=='__main__':
    assert {''.join(sorted(x)) for x in subsets(V) if x and not any(c<=x for c in C)
        and ('b' not in x or 'a' in x) and ('d' not in x or 'c' in x)}==set(single)|{'acd'}
    seed();raised();repeated()
    print('PASS')
