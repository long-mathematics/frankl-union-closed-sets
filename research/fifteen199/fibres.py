from exp import *
from itertools import combinations_with_replacement
from collections import Counter
from math import factorial
def patterns():
    v=set()
    for i in range(128,256):
        h=[x for x in range(8) if i>>x&1]
        if all(i>>(x|y)&1 for x in h for y in h):
            freq=tuple(sum(x.bit_count()==a for x in h) for a in range(4))
            pair=Counter((x.bit_count(),y.bit_count(),(x|y).bit_count()) for x in h for y in h if x!=y and x.bit_count()<=y.bit_count())
            v.add((freq,tuple(sorted(pair.items()))))
    return sorted(v)
def fibres(r,n,T,A):
    # all rows including marks and empty
    def pop(a):
        return ([(F(a),1)] if a in A else [])+([(S(a),1)] if a>=n-3 else [])
    def pair(a,b,u):
        row=([(k(a,b,u),1)] if a in A and b in A else [])
        for x,y in [(a,b),(b,a)]:
            if x in A and y>=n-3:row.append((W(x,y,u),1))
        if a>=n-3 and b>=n-3:
            for v,marks in r.masks:
                row.append((v,sum(1 for x in marks for y in marks if x.bit_count()==a and y.bit_count()==b and (x|y).bit_count()==u)))
        return row
    def typ(t):
        return list(combinations_with_replacement(range(4),t))
    def count(x,s):
        prod=factorial(len(x))*comb(n-3*T,s)
        for i in range(4):
            p=x.count(i)
            prod=prod*comb(3,i)**p//factorial(p)
        return prod
    def mult(row,a):
        return [(v,w*a) for v,w in row]
    U=n-3*T
    B=defaultdict(list);G=defaultdict(list);I=defaultdict(list)
    for s in range(U+1):
        for x in typ(T):
            a=sum(x)+s
            var=('occ',x,s)
            B[a].append((var,1))
            r.add([(var,1)],'ocap',x,s,bb=count(x,s))
            for i in set(x):G[a,i].append((var,x.count(i)))
            if s==0 and not (1 in x or 2 in x):
                r.eq([(var,1)],'ocube',x,bb=count(x,s))
    for a,terms in B.items():
        r.eq(terms+mult(pop(a),-1),'opop',a,bb=int(a==0))
        if a>=3:
            for i in range(4):
                u=a+3-i
                if u<=n:r.eq(G[a,i]+mult(pair(3,a,u),-1),'ointer',a,i)
    pat=patterns()
    for s in range(U+1):
        for x in typ(T-1):
            a=sum(x)+s
            available=[]
            for j,(f,pr) in enumerate(pat):
                if any(f[i] and (a+i in (1,2) or (a+i==3 and (1 in x or 2 in x or s or i in (1,2)))) for i in range(4)):continue
                var=('fibre',s,x,j)
                available.append((var,f))
                for (l,h,t),z in pr:
                    if a+l>=3:I[a+l,a+h,a+t].append((var,z))
            r.add([(v,1) for v,f in available],'nbase',s,x,bb=T*count(x,s))
            for i in range(4):
                y=tuple(sorted(x+(i,)))
                r.eq([(v,f[i]) for v,f in available]+[(('occ',y,s),-y.count(i))],'traces',s,x,i)
    for key,terms in I.items():r.add(terms+mult(pair(*key),-1),'same',*key)
