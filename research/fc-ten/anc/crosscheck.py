"""Independent check using named points and direct counts of sources."""
from fractions import Fraction as Q
from itertools import combinations, chain, product
if not __debug__: raise RuntimeError('Enable assertions')
def subsets(V):
    return (frozenset(t) for size in range(len(V)+1) for t in combinations(V,size))
def income(p):
    return Q(sum(p)+2*(p[0]+p[1]),13)
A=set('abcd')
codes={'a':'212 220 300 030','c':'210 210 202 020','ab':'111 111 200 020',
       'ac':'454 650 703 080','cd':'330 330 402 042'}
first={'a':[5,4,3,3],'c':[3,3,4,2],'ab':[3,3,2,2],
       'ac':[13,11,10,8],'cd':[6]*4,'acd':[9,8,7,7]}

def blocks(mask,j=None):
    data=[first[mask]]
    for i in range(1,5):
        h=sum(map(income,data))
        factor=[12,12,9,9] if i==j else [Q(21,2)]*2+[8]*2
        data.append([f*h for f in factor])
    return data

def least(mask):
    # Enumerate possible counts of selected points in each later block and
    # outside them. Compute cheapest subtotal for each test cardinality.
    price=blocks(mask)
    r=10-len(mask)
    groups=[sorted(p) for p in price[1:]]+[[sum(map(income,price))]*r]
    ans=[None]*(r+1)
    for ns in product(range(5),range(5),range(5),range(5),range(r+1)):
        if sum(ns)!=r:continue
        if mask=='ab' and ns[:2]==(4,4):continue
        tail=sorted(chain.from_iterable(g[:n] for g,n in zip(groups,ns)))
        for s in range(r+1):
            t=sum(tail[:s])
            if ans[s] is None or t<ans[s]:ans[s]=t
    assert None not in ans
    return ans

def fixed(mask,code,p,prefix,unit=1,extra=0):
    tail=set(range(10-len(mask)))
    edges=[set('abc'),set('abd'),set(mask)|tail]
    weights=dict(zip('abcd',p))
    count=0
    for v,word in zip('abcd',code.split(),strict=True):
        row=[int(a)*unit for a in word]
        assert sum(row)+extra==weights[v]
        assert all(a==0 or v in e for a,e in zip(row,edges))
        for local in subsets(A-{v}):
            for t in range(len(tail)+1):
                S=local|set(range(t))
                if any(v in e and e-{v}<S for e in edges):continue
                charge=sum(a for e,a in zip(edges,row) for D in subsets(e&S) if D)
                assert charge<=sum(weights[z] for z in local)+prefix[t]
                count+=1
    return count

def amount(v,x):
    # An independent transcription of the source-dependent rule.
    if v=='a':
        if 'b' in x:return (2,7,0)
        if len(x)==2:return (8,0,1)
        if 'c' in x:return (6,0,3)
        if 'd' in x:return (0,6,3)
        return (6,2,1)
    if v=='b':
        if 'c' in x:return (8,0,0)
        if 'd' in x:return (0,8,0)
        return (4,4,0)
    z=0 if 'b' in x else 2
    return (7-z,0,z) if v=='c' else (0,7-z,z)

def adaptive():
    p=dict(zip('abcd',first['acd']))
    prices=least('acd')
    links=[set('abc'),set('abd'),set('acd')]
    count=0
    # For each fixed source, enumerate choices of local difference.
    # The tail choices are counted directly by cardinality.
    for v in A:
        for X in subsets(A-{v}):
            if any(v in e and e-{v}<=X for e in links[:2]):continue
            row=amount(v,X)
            assert sum(row)==p[v] and all(a==0 or v in e for a,e in zip(row,links))
        for q in subsets(A-{v}):
            for s in subsets(q):
                for t in range(8):
                    if not s and not t:continue
                    if any(v in e and e-{v}<=q and (t or not s<=e) for e in links[:2]):continue
                    for H in subsets(s):
                        for z in range(t+1):
                            cost=0
                            for X in subsets(q):
                                d=q-X
                                if not H<=d<=s:continue
                                if any(v in e and e-{v}<=X for e in links[:2]):continue
                                for j,(e,a) in enumerate(zip(links,amount(v,X))):
                                    if not a or not d<=e:continue
                                    if j<2:
                                        if z==0 and d:cost+=a
                                    else:
                                        cost+=a*sum(1 for T in subsets(range(t))
                                                    if set(range(z))<=T and (T or d))
                            size=1+len(H)+z
                            assert size*cost<=sum(p[i] for i in s)+prices[t]+(p[v] if size>1 else 0)
                            count+=1
    return count
def closed(D,chosen=frozenset(),banned=frozenset()):
    unused=D-chosen-banned
    if not unused:
        if chosen:yield chosen
        return
    # Grow a union-closed collection relative to the domain D.
    x=min(unused,key=lambda t:(-len(t),tuple(sorted(t))))
    yield from closed(D,chosen,banned|{x})
    new=chosen|{x}|{x|a for a in chosen if x|a in D}
    if not new&banned:yield from closed(D,new,banned)

def checkpool(L,prices):
    cube=list(subsets(set.union(*L)))
    possible=[x for x in cube if all(not (e<=x) for e in L)]
    Dcount=Xcount=0
    ptable={}
    for outer in subsets(possible):
        if not outer or any(a<b for a,b in product(outer,repeat=2)):continue
        D=set(chain.from_iterable(subsets(x) for x in outer))
        Dcount+=1
        # Minimal supported supersets for each individual source
        rel={}
        for x in D:
            top=[y for y in cube if y not in D and y>=x]
            rel[x]=[y for y in top if not any(z<y for z in top)]
        for X in closed(D):
            Xcount+=1
            grouping={}
            for x in X:
                for y in rel[x]:grouping.setdefault(y,[]).append(y-x)
            caps=[0]*len(prices)
            for collection in grouping.values():
                R=frozenset.union(*collection)
                count=1+len(frozenset.intersection(*collection))
                if (R,count) not in ptable:
                    values=[]
                    for w,v,h in prices:
                        cost=sum(w[t] for t in R)
                        values.append(min(Q(cost),Q(cost+v,count))/h)
                    ptable[R,count]=values
                caps=[a+b for a,b in zip(caps,ptable[R,count])]
            assert min(caps)>=len(X)
    print('local domains',Dcount,'source collections',Xcount)

def pref(L):return [sum(sorted(L)[:i]) for i in range(len(L)+1)]
if __name__=='__main__':
    print('First block by tail size',sum(fixed(x,w,first[x],least(x)) for x,w in codes.items()))
    print('Source enumeration by tail size',adaptive())
    for j in [1,2]:
        B=blocks('ab',j)
        h=sum(map(income,B[:j]))
        fixed('ab',codes['ab'],B[0],pref(B[1]+B[2]))
        fixed('ab','551 551 800 080',B[j],pref(B[j+1]+B[j+2]),h,h)
        print('Overlap',j,'passed')
    checkpool([{0,1}],[([Q(21,2)]*2,8,7)])
    checkpool([{0,1},{0,2}],[([Q(21,2),8,8],Q(21,2),Q(19,2))])
    P=list(first.values())+[[21,21,16,16],[12,12,9,9]]
    checkpool([{0,1,2},{0,1,3}],[(p,income(p),income(p)) for p in P])
    print('PASS')
