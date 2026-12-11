from exp import *
from itertools import combinations
from collections import Counter
@cache
def profiles(u):
    top=(1<<u)-1
    out=set()
    for j in range(u//3+1):
        tri=[7<<3*i for i in range(j)]
        for k4 in range({4:0,5:4,6:6}[u]+1):
            for fours in combinations([s for s in range(top) if s.bit_count()==4],k4):
                low=tuple(tri)+fours
                forced={x|y for x,y in combinations(low,2) if x|y<top}
                if not all(x in low for x in forced if x.bit_count()<5):continue
                fives=[s for s in range(top) if s.bit_count()==5]
                if any(sum(x&v==x for x in fours)>4 for v in fives):continue
                fixed=[x for x in fives if x in forced]
                opt=[x for x in fives if x not in forced]
                for msk in range(1<<len(opt)):
                    rows=low+tuple(fixed)+tuple(x for i,x in enumerate(opt) if msk>>i&1)+(top,)
                    z=Counter((x.bit_count(),y.bit_count()) for x in rows for y in rows if x|y==top)
                    out.add(tuple(z[a,b] for a in range(3,u+1) for b in range(a,u+1)))
    return sorted(out)
def more(n,m,c,r,A,groups,lin,rhs,mode,max_star=4):
    L=m-n-2;t=m//2-n
    T=int(mode[0]) if mode else -1
    B=range(n-max_star,n+1)
    def co(a,b):
        return ([(k(a,b,b),1)] if b in A else [])+([(W(a,b,b),1)] if b in B else [])
    def mul(terms,w):
        return [(v,a*w) for v,a in terms]
    def pop(u):return ([(F(u),1)] if u in A else [])+([(S(u),1)] if u in B else [])
    def z(a,b):return [(k(a,b,u),1) for u in range(max(a,b),min(n,a+b)+1)]
    if T in (8,9):
        minimum=3 if T==8 else 2
        r.add([(F(3),-1)],"many",bb=-minimum)
        for a in A:r.add(mul(z(a,3),-1)+[(F(a),minimum)],"ctlo",a)
        K=max(14,(22*(n-3)+52)//23)
        r.add([(k(3,b,b+3),-1) for b in range(3,n-2)]+[(F(3),2*K+1)],"avoidT")
        r.add([(k(3,b,b+3),b+3-n) for b in range(3,n-2)]+[(F(3),K*(n-3))],"avoidTx")
        r.add([(("cube",b),1) for b in range(3,8)],"cbase")
        for b in range(n-4,n-1):r.eq([(W(3,b,b+1),1)],"isol",b)
        T=-1
    if T>=0:
        r.eq([(F(3),1)],'tri',bb=T)
        for a in A:
            r.eq(z(a,3)+[(F(a),-T)],'ct',a)
        if T:
            disj=[(k(3,b,b+3),1) for b in range(3,n-2)]
            K=max(14,(22*(n-3)+52)//23)
            r.add(mul(disj,-1),'avoidT',bb=-T*(2*K+1))
            r.add([(k(3,b,b+3),b+3-n) for b in range(3,n-2)],'avoidTx',bb=-T*K*(n-3))
            r.add([(('cube',b),1) for b in range(3,8)],'cbase')
            for b in range(n-4,n):
                r.eq([(W(3,b,u),1) for u in range(b,min(n,b+3)+1)]+[(S(b),-T)],'tm',b)
                if b<n-1:r.eq([(W(3,b,b+1),1)],"isol",b)
            for j in range(1,T+1):r.add(mul(pop(3*j),-1),'Tsub',j,bb=-comb(T,j))
    for a in A:
        for b in A:
            for u in range(max(a,b),min(a+b,n)+1):
                if a+b<=u+1:
                    r.add([(k(a,b,u),1)]+mul(co(a,u),-comb(a,a+b-u)),'comp',a,b,u)
    for u,vv in json.loads((ROOT/'facets.json').read_text()).items():
        u=int(u)
        for i,vec in enumerate(vv):
            r.add([(k(4,4,u),vec[1]),(k(4,u,u),vec[0]),(F(u),-vec[-1])]+[(k(a,u,u),vec[a-3]) for a in range(5,u)],'local',u,i)
    for a,table in {4:{4:1,5:4,6:6,7:9,8:11},5:{5:1,6:6,7:13},6:{6:1,7:7,8:25}}.items():
        for b in range(max(table)+1,n+1):table[b]=table[b-1]*b//(b-a)
        for b,h in table.items():
            if h<=L:r.add(co(a,b)+mul(pop(b),-h),'fc',a,b)
    # low rank output profiles
    fixed=[]
    for u in (4,5,6):
        pairs=[(a,b) for a in range(3,u+1) for b in range(a,u+1)]
        pp=[row for row in profiles(u) if T<0 or row[pairs.index((3,u))]<=T]
        for j,(a,b) in enumerate(pairs):
            r.eq([(k(a,b,u),1)]+[(('o',u,i),-row[j]) for i,row in enumerate(pp) if row[j]],'profile',a,b,u)
        for i,row in enumerate(pp):
            h=2*c+sum(v*(1+(a!=b)) for v,(a,b) in zip(row,pairs))
            fixed.append((('o',u,i),100*h*logs(h,L)[0]//LOG))
    lin=lin+fixed
    groups=groups[:1]+groups[4:]
    extensions(n,m,r,A)
    return r,A,groups,lin,rhs

BALANCED=[[(0,0,0)],[(0,0,0)],[(0,4,0),(2,0,2)],[(0,4,0),(4,1,3)],[(0,16,8),(4,6,4),(6,4,4)],[(0,24,8),(2,22,8),(4,18,8),(6,8,4),(8,6,4)]]

def extensions(n,m,r,A):
    # support of many full partitions

    possible=[(p,*row) for p,rows in enumerate(BALANCED) for row in rows]
    for j,key in enumerate([F(8),k(4,4,8),k(5,8,8),k(6,8,8),k(7,8,8)]):
        terms=[(('pairs',i),[1,2*p,x,y,z][j]) for i,(p,x,y,z) in enumerate(possible)]+[(key,-1)]
        (r.eq if j<=1 else r.add)(terms,'part8',j)
