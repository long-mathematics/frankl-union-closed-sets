"""Independent bit-mask pooled checks."""
from fractions import Fraction as F
from itertools import product
from math import lcm
if not __debug__: raise RuntimeError("Enable assertions")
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
    check_local(2,[3],[([21,21],16,14)])
    check_local(3,[3,5],[([21,16,16],21,19)])
    P=[[5,4,3,3],[3,3,4,2],[3,3,2,2],[13,11,10,8],[6,6,6,6],[9,8,7,7],
       [21,21,16,16],[9,9,7,6],[21,21,18,16],[23,21,16,16],[300,300,201,201]]
    check_local(4,[7,11],[(p,g(p),g(p)) for p in P])
    print("PASS")
