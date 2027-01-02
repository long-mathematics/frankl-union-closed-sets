"""Fixed and pooled certificates for uniformities five through nine."""
from itertools import product
from fractions import Fraction as F
from math import lcm
if not __debug__: raise RuntimeError("Enable assertions")

# Masses at each center on (abc,abd,E), including zeros.
ROWS={
 1: ((2,1,3),(2,2,0),(3,0,0),(0,2,0)),
 4: ((2,1,0),(2,1,0),(2,0,2),(0,2,0)),
 3: ((1,1,1),(1,1,1),(2,0,0),(0,2,0)),
 5: ((1,2,2),(2,2,0),(2,0,1),(0,3,0)),
12: ((1,1,0),(1,1,0),(1,0,1),(0,1,1)),
13: ((4,4,3),(5,5,0),(6,0,3),(0,6,3))
}

def g(p):
    return F(3*p[0]+3*p[1]+p[2]+p[3],13)

def subsets(x):
    y=x
    while True:
        yield y
        if not y: return
        y=(y-1)&x

def weight(p,s):
    return sum(a for i,a in enumerate(p) if s>>i&1)

def check_first(k,m):
    assert set(ROWS)=={a+4*b for a,b in product((0,1,3),repeat=2)}-{0,7,15}
    number=0
    for x,rows in ROWS.items():
        p=list(map(sum,rows))
        assert min(p)>0
        h=g(p)
        later=[]
        for _ in range(m-1):
            block=[21*h/2,21*h/2,8*h,8*h]
            later+=block
            h+=g(block)
        r=k-x.bit_count()
        P=p+sorted(later+[h]*r)[:r]
        e=x+16*((1<<r)-1)
        for i,row in enumerate(rows):
            links={}
            for edge,a in zip((7,11,e),row):
                assert a>=0
                if edge>>i&1:links[edge^(1<<i)]=a
                else:assert a==0
            for s in subsets(((1<<len(P))-1)^(1<<i)):
                if any(s!=t and s&t==t for t in links):continue
                cost=sum(a*((1<<(s&t).bit_count())-1) for t,a in links.items())
                assert cost<=weight(P,s),(k,m,x,i,s,cost,weight(P,s))
                number+=1
    print("Rank",k,"blocks",m,"first-block tests including empty",number)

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
    for k in range(5,10): check_first(k,4)
    check_local(2,[3],[([21,21],16,14)])
    check_local(3,[3,5],[([21,16,16],21,19)])
    P=[list(map(sum,rows)) for rows in ROWS.values()]+[[21,21,16,16]]
    check_local(4,[7,11],[(p,g(p),g(p)) for p in P])
    print("PASS")
