"""Integer verification of the seven-point path exclusion."""
import sys, json
from pathlib import Path
from collections import Counter
from itertools import combinations
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from system import setup
if not __debug__: raise RuntimeError('enable assertions')

def sharp():
    data=json.loads((HERE/'P3.json').read_text())
    T=[7,28,112]
    assert data['triples']==T
    w,t,D,perms,rows=(data[k] for k in ('weights','threshold','denominator','permutations','rows'))
    assert w==[102,102,195,140,195,102,102] and t==466 and D==1
    assert all(type(i)==int for i in w+[t,D])
    assert perms and len(set(map(tuple,perms)))==len(perms)
    G={0}
    for a in T:G|={s|a for s in G}
    assert 127 in G
    forced=[{a|g for g in G} for a in range(128)]
    coeff=Counter()
    def product(a,b):
        if b in forced[a]:return (a,)
        if a in forced[b]:return (b,)
        return tuple(sorted((a,b)))
    group=set(map(tuple,perms))
    for perm in perms:
        assert sorted(perm)==list(range(7))
        assert all(tuple(perm[i] for i in q) in group for q in perms)
        f=[sum(1<<j for i,j in enumerate(perm) if a>>i&1) for a in range(128)]
        assert {f[a] for a in T}==set(T)
        for m,x,k,P,Q in rows:
            assert type(m)==int and m>0 and k in (0,1,2)
            assert len(P)==max(1,len(Q))
            assert all(type(a)==int and 0<=a<128 for a in [x]+P+Q)
            x=f[x]
            P,Q=[f[a] for a in P],[f[a] for a in Q]
            if Q:
                assert len(set(Q))==len(Q)
                assert all(P[0] in forced[a] or (k==0 and P[0] in forced[a|x]) for a in Q)
                if len(Q)>1:
                    assert len(set(P[1:]))==1
                    assert all(a|b==P[1] for a,b in combinations(Q,2))
            for sign,terms in ((1,P),(-1,Q)):
                for a in terms:
                    if k==2:
                        coeff[(a,)]+=sign*m
                        coeff[product(x,a)]-=sign*m
                    else:coeff[product(x,a)]+=sign*m
    assert all(len(key)==1 or val==0 for key,val in coeff.items())
    for a in range(128):
        cost=sum(v for i,v in enumerate(w) if a>>i&1)-t
        assert coeff[a,]==cost*D*len(perms)
    print('Path score verified on 128 traces with',len(rows)*len(perms),'expanded inequalities')
    def impure(node,Y,B):
        forced=set(Y)
        for a in Y:forced|={x|a for x in forced}
        must={a|g for a in forced for g in G}
        if node is None:
            assert must&B
            return []
        if isinstance(node,list):
            a,y,n=node
            assert type(a)==int and 0<=a<128
            return impure(y,Y|{a},B)+impure(n,Y,B|{a})
        rem=[10**7*(sum(v for j,v in enumerate(w)if a>>j&1)-t)for a in range(128)]
        for m,i,j,k,l in node['m']:
            assert type(m)==int and m>0
            assert all(type(a)==int and 0<=a<128 for a in (i,j,k,l))
            assert (j==l and i in {k|g for g in G}) or (
                j==(k|l) and all(i in {a|g for g in G} for a in (k,l)))
            rem[i]-=m;rem[j]-=m;rem[k]+=m;rem[l]+=m
        value=sum(v if a in must else min(0,v)for a,v in enumerate(rem)if a not in B)
        assert value>465*10**7
        return [value]
    values=impure(json.loads((HERE/'P3local.json').read_text()),{127},{0})
    print('Impure fibres, scaled lower bounds with denominator 10000000',values)

def double():
    data=json.loads((HERE/'D3.json').read_text())
    assert data['triples']==[7,11,52] and data['weights']==[111,111,127,74,68,68] and data['threshold']==278
    G={0}
    for a in data['triples']:G|={x|a for x in G}
    assert 63 in G
    perms=set(map(tuple,data['permutations']))
    assert perms and len(perms)==len(data['permutations'])
    for p in perms:
        assert sorted(p)==list(range(6)) and all(tuple(p[i] for i in q) in perms for q in perms)
        assert {sum(1<<j for i,j in enumerate(p) if x>>i&1)for x in G}==G
    for d,a,b,c in [(1,0,222,0),(39,56,8322,-2576),(3,16,114,-736)]:
        co=[d*(sum(v for j,v in enumerate(data['weights'])if i>>j&1)-278)-a for i in range(64)]
        co[-1]-=b
        co[0]-=c-b
        def visit(node,Y,B):
            forced=set(Y)
            for x in Y:forced|={x|i for i in forced}
            must={x|g for x in forced for g in G}
            if node is None:
                assert must&B
                return []
            if isinstance(node,list):
                x,y,n=node
                assert type(x)==int and 0<=x<64
                return visit(y,Y|{x},B)+visit(n,Y,B|{x})
            rem=[10**7*v for v in co]
            for m,i,j,k,l in node['m']:
                assert type(m)==int and m>0
                assert all(type(x)==int and 0<=x<64 for x in (i,j,k,l))
                assert (j==l and i in {k|g for g in G}) or (
                    j==(k|l) and all(i in {x|g for g in G} for x in (k,l)))
                rem[i]-=m;rem[j]-=m;rem[k]+=m;rem[l]+=m
            val=sum(v if i in must else min(0,v) for i,v in enumerate(rem)if i not in B)
            assert val> -10**7
            return [val]
        values=visit(json.loads((HERE/('D3loc'+str(d)+'.json')).read_text()),{63},set())
        print('Double overlap',d,a,b,c,'scaled residuals with denominator 10000000',values)

def linear(file,expected):
    name,lo,hi,sol=json.loads((HERE/file).read_text())
    assert [name,lo,hi]==[expected,0,3]
    rows=setup(expected,0,3)
    total=Counter()
    for i,w in sol:
        assert type(i)==type(w)==int and 0<=i<len(rows) and w>0
        for k,v in rows[i].items():
            assert type(v)==int
            total[k]+=w*v
    margin=total.pop((),0)+sum(min(0,v) for v in total.values())
    print(len(rows),'inequalities,',len(set().union(*rows)),'keys including constant,',len(sol),'multipliers')
    assert margin>0
    print('Contradiction margin',margin)
def replay():
    sharp()
    linear('rP30.cert','P3')
    double()
    linear('pD30.cert','D3')
    counts=Counter()
    for a in range(6):
        for b in range(4):
            for c in range(4):
                for d in range(3):
                    for e in range(3):
                        if 3*a+4*b+5*c+6*d+7*e>15:continue
                        t=a+2*(b+c)+3*(d+e)
                        counts['all']+=1
                        if t>6:counts['seven']+=1
                        elif e:counts['path']+=1
                        elif d:counts['double']+=1
                        elif b>=2 and a+b+c>=3:counts['two doubles plus one']+=1
                        elif b+c>=2 and a+b+c>=3:counts["mixed"]+=1
                        else:
                            assert t<=5
                            counts["left"]+=1
    assert counts['left']==17
    print(dict(sorted(counts.items())))
if __name__=='__main__': replay()
