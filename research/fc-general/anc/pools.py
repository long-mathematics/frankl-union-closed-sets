"""Source-first enumeration of pooled payments, in scaled integers."""
from itertools import combinations

if not __debug__:raise RuntimeError("Run with assertions enabled")

def powerset(A):
    a=list(A)
    return (frozenset(c) for i in range(len(a)+1) for c in combinations(a,i))

def audit(links,prices):
    V=frozenset.union(*links)
    cube=list(powerset(V))
    sub={x:frozenset(powerset(x)) for x in cube}
    valid={x for x in cube if sub[x].isdisjoint(links)}
    # Column vectors of capacities scaled by 60 to clear all sharing denominators.
    capacity={}
    for R in cube:
        for order in range(1,len(R)+2):
            cap=[]
            for price,center,rate in prices:
                p=sum(price[i] for i in R)
                cap.append(min(60*p,(60//order)*(p+center)))
            capacity[R,order]=cap
    domains=set()
    pairs=0
    tight=[0]*len(prices)
    for X in powerset(valid):
        if not X:continue
        must=frozenset.union(*(sub[x] for x in X))
        absent={a|b for a,b in combinations(X,2) if a|b not in X}
        if not must.isdisjoint(absent):continue
        permitted={x for x in valid if sub[x].isdisjoint(absent)}
        for optional in powerset(permitted-must):
            D=must|optional
            if any(not sub[x]<=D for x in optional):continue
            domains.add(D)
            pairs+=1
            # For a fixed y, a source x is eligible iff the interval [x,y)
            # has no point in the supported family. Scan via forbidden subrows.
            slack=[-60*len(X)*r for p,c,r in prices]
            for y in cube:
                if y in D:continue
                forbidden=sub[y]-D-{y}
                arrivals=[x for x in X if x<y and all(not x<=z for z in forbidden)]
                if not arrivals:continue
                R=y-frozenset.intersection(*arrivals)
                order=1+len(y-frozenset.union(*arrivals))
                assert order<=5 and 60%order==0
                slack=[a+b for a,b in zip(slack,capacity[R,order])]
            assert min(slack)>=0,(D,X,slack)
            for j,s in enumerate(slack):tight[j]+=s==0
    print(len(V),'points, domains',len(domains),'pairs',pairs,'tight by price list',tight)
    return len(domains),pairs

def test():
    assert audit([frozenset([0,1])],[([21,21],16,14)])==(4,14)
    assert audit([frozenset([0,1]),frozenset([0,2])],[([21,16,16],21,19)])==(10,86)
    P=[(5,4,3,3),(3,3,4,2),(3,3,2,2),(13,11,10,8),(6,6,6,6),(9,8,7,7),
       (21,21,16,16),(9,9,7,6),(21,21,18,16),(23,21,16,16),(300,300,201,201)]
    data=[]
    for a,b,c,d in P:
        g13=3*(a+b)+c+d
        data.append(([13*a,13*b,13*c,13*d],g13,g13))
    assert audit([frozenset([0,1,2]),frozenset([0,1,3])],data)==(133,30865)
    print("PASS")
if __name__=='__main__':test()
