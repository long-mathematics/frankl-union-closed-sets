"""Independent enumeration of the local payment tests using Python sets."""
from fractions import Fraction as Q
from itertools import combinations, chain, product
from math import lcm

if not __debug__: raise RuntimeError('Enable assertions')
def subsets(V):
    return (frozenset(t) for size in range(len(V)+1) for t in combinations(V,size))

# Each string records the masses on abc, abd, exception respectively.
certs={'a':'213 220 300 020', 'c':'210 210 202 020',
       'ab':'111 111 200 020','ac':'122 220 201 030',
       'cd':'110 110 101 011','acd':'443 550 603 063'}

def income(p):
    return Q(sum(p)+2*(p[0]+p[1]),13)
def first(k,m):
    tests=0
    for mask,code in certs.items():
        r=k-len(mask)
        E=set(mask)|set(range(r))
        edges=[set('abc'),set('abd'),E]
        masses=[list(map(int,u)) for u in code.split()]
        W=dict(zip('abcd',map(sum,masses)))
        later=[]
        h=income(list(W.values()))
        for j in range(1,m):
            later.extend([8*h]*2+[Q(21,2)*h]*2)
            h*=Q(92,13)
        # Instead of computing an intersection coefficient, count nonempty
        # subfaces and use the cheapest possible total for each tail size.
        prefix=[sum(sorted(later+[h]*r)[:i]) for i in range(r+1)]
        for v,row in zip('abcd',masses):
            assert all(a==0 or v in e for e,a in zip(edges,row))
            assert sum(row)>0
            for local in subsets(set('abcd')-{v}):
                for size in range(r+1):
                    S=local|set(range(size))
                    if any(v in e and e-{v}<S for e in edges): continue
                    b=sum(W[u] for u in local)+prefix[size]
                    a=sum(a for e,a in zip(edges,row) for T in subsets(e&S) if T)
                    assert a<=b
                    tests+=1
    print(k,'first-block tests by tail size',tests)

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

if __name__=='__main__':
    for k in range(5,10):first(k,4)
    checkpool([{0,1}],[([Q(21,2)]*2,8,7)])
    checkpool([{0,1},{0,2}],[([Q(21,2),8,8],Q(21,2),Q(19,2))])
    P=[[6,4,3,2],[3,3,4,2],[3,3,2,2],[5,4,3,3],[2]*4,[11,10,9,9],[21,21,16,16]]
    checkpool([{0,1,2},{0,1,3}],[(p,income(p),income(p)) for p in P])
    print('PASS')
